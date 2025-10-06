import streamlit as st
from pathlib import Path
import base64
from datetime import datetime
import pandas as pd
import folium
from streamlit_folium import st_folium

# ================================
# APP CONFIGURATION
# ================================
st.set_page_config(page_title="🌱 BioCloud 5.5", layout="wide", initial_sidebar_state="collapsed")

# ================================
# LOAD PROFESSIONAL CSS
# ================================
current_dir = Path(__file__).parent

custom_css = """
<style>
/* ===== Global Styles ===== */
body {
    background: url('https://www.google.com/imgres?q=imagenes%20del%20espacio%20en%204k&imgurl=https%3A%2F%2Fwallpapers.com%2Fimages%2Fhd%2F4k-space-asteroid-widescreen-hge1jdvpr1cb86b2.jpg&imgrefurl=https%3A%2F%2Fes.wallpapers.com%2F4k-espacio&docid=xrJrpFW1yxEysM&tbnid=LU2fgIDA5zjUNM&vet=12ahUKEwiNr9jGr46QAxV2ILkGHekOLDkQM3oECCQQAA..i&w=1920&h=1080&hcb=2&ved=2ahUKEwiNr9jGr46QAxV2ILkGHekOLDkQM3oECCQQAA') no-repeat center center fixed;
    background-size: cover;
    font-family: "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
    color: #f5f7fa;
}
h1,h2,h3 { color: #ffffff; font-weight:600; text-shadow: 1px 1px 5px #000; }

/* ===== Overlay for professional look ===== */
.overlay {
    background-color: rgba(0,0,0,0.5);
    padding: 20px;
    border-radius: 15px;
}

/* ===== TITLE AND SUBTITLE ===== */
.title {
    font-family:'Poppins', sans-serif;
    font-size:50px;
    font-weight:700;
    text-align:center;
    color:#00ffea;
    margin-bottom:5px;
    text-shadow: 2px 2px 6px #000;
}
.subtitle {
    font-family:'Roboto', sans-serif;
    font-size:22px;
    font-weight:400;
    text-align:center;
    color:#ffffff;
    margin-bottom:30px;
    text-shadow: 1px 1px 5px #000;
}

/* ===== COUNTRY CARDS ===== */
.country-card {
    background-color: rgba(255,255,255,0.85);
    color: #0b3d91;
    border-radius:15px;
    padding:15px 25px;
    margin:8px;
    box-shadow:0 4px 15px rgba(0,0,0,0.3);
    display:flex;
    align-items:center;
    transition:0.3s;
    font-weight:600;
}
.country-card:hover {
    background-color: rgba(0,255,234,0.85);
    transform: scale(1.05);
    color: #000;
}

/* ===== MAP LEGEND ===== */
.legend {
    position: fixed; bottom:40px; left:40px;
    width:240px; z-index:9999;
    font-size:14px; background-color: rgba(255,255,255,0.9);
    color:black; border:2px solid #0b3d91;
    padding:12px; border-radius:10px;
    box-shadow:0 5px 15px rgba(0,0,0,0.3);
}
.legend b { color:#0b3d91; }

/* ===== MAP PREVIEW ===== */
.preview {
    border: 2px solid #16a085;
    border-radius: 10px;
    overflow: hidden;
    margin: 20px auto;
    width: 90%;
    max-width: 1200px;
    display: flex;
    justify-content: center;
}

/* ===== STATUS ===== */
.status {
    font-size:14px;
    color:#ffffff;
    text-align:right;
    margin-top:15px;
    font-style:italic;
    text-shadow: 1px 1px 3px #000;
}
</style>
"""
st.markdown(custom_css, unsafe_allow_html=True)

# ================================
# LOGO + TITLE
# ================================
logo_path = current_dir / "assets" / "logo_BioKawsay.png"

def img_to_base64(img_path):
    with open(img_path, "rb") as f:
        return base64.b64encode(f.read()).decode()

if logo_path.exists():
    logo_base64 = img_to_base64(logo_path)
    st.markdown(f"""
    <div class='overlay' style='text-align:center; margin-bottom:20px;'>
        <img src='data:image/png;base64,{logo_base64}' style='width:100%; max-width:400px; height:auto; margin-bottom:15px;'/>
        <div class='title'>🌱 BioCloud — Air Quality Platform</div>
        <div class='subtitle'>Monitor and protect the air you breathe</div>
    </div>
    """, unsafe_allow_html=True)

# ================================
# GLOBAL MAP WITH DETAILED TOOLTIP
# ================================
st.markdown("<div class='overlay'><h3 style='text-align:center;'>Global Map Preview</h3></div>", unsafe_allow_html=True)

# Load CSV data
data_path = current_dir / "data" / "openaq.csv"
if data_path.exists():
    df = pd.read_csv(data_path, sep=';')
    df_pm25 = df[df['Pollutant'].str.lower().str.contains('pm2.5|pm25', na=False)]
    df_pm25 = df_pm25[df_pm25['Value']>=0]
    coords = df_pm25['Coordinates'].str.split(',', expand=True)
    df_pm25['Latitude'] = pd.to_numeric(coords[0], errors='coerce')
    df_pm25['Longitude'] = pd.to_numeric(coords[1], errors='coerce')
else:
    st.error(f"⚠️ CSV not found: {data_path}")
    df_pm25 = pd.DataFrame(columns=['Country Label','Country Code','City','Value','Latitude','Longitude'])

# Create map
m = folium.Map(location=[20,0], zoom_start=2, tiles="cartodbpositron")

for _, row in df_pm25.iterrows():
    tooltip_html = f"""
    <b>City:</b> {row.get('City','N/A')}<br>
    <b>Country:</b> {row.get('Country Label','N/A')}<br>
    <b>Pollution:</b> {row.get('Value',0):.2f} µg/m³<br>
    <b>Lat/Lon:</b> {row.get('Latitude','N/A')}, {row.get('Longitude','N/A')}
    """
    value = row.get('Value',0)
    color = 'green' if value<=20 else 'orange' if value<=35 else 'red'
    lat, lon = row.get('Latitude',0), row.get('Longitude',0)
    if pd.notnull(lat) and pd.notnull(lon):
        folium.CircleMarker(
            location=[lat, lon],
            radius=5,
            color=color,
            fill=True,
            fill_color=color,
            fill_opacity=0.7,
            tooltip=tooltip_html
        ).add_to(m)

# ================================
# FLOATING LEGEND OVER MAP
# ================================
legend_html = """
<div class="legend">
<b>🌍 PM2.5 Legend</b><br>
<span style="color:green;">■</span> Low (0-20)<br>
<span style="color:orange;">■</span> Moderate (21-35)<br>
<span style="color:red;">■</span> High (>35)
</div>
"""
m.get_root().html.add_child(folium.Element(legend_html))

# Show map
st_folium(m, width=900, height=500)

# ================================
# TOP 10 COUNTRIES WITH LOWEST AND HIGHEST POLLUTION
# ================================
df_grouped = df_pm25.groupby(['Country Label','Country Code'], as_index=False)['Value'].mean()
df_grouped = df_grouped.rename(columns={'Value':'Pollution'})

top_10_low = df_grouped.nsmallest(10,'Pollution')
top_10_high = df_grouped.nlargest(10,'Pollution')

# Show professional cards - LOWEST pollution
st.markdown("<div class='overlay'><h3 style='text-align:center;'>Top 10 Countries with Lowest Air Pollution (PM2.5 µg/m³)</h3>", unsafe_allow_html=True)
st.markdown("<div style='display:flex; justify-content:center; flex-wrap:wrap;'>", unsafe_allow_html=True)
for _, row in top_10_low.iterrows():
    flag_path = current_dir / "assets" / "flags" / f"{row['Country Code']}.png"
    flag_html = f"<img src='data:image/png;base64,{img_to_base64(flag_path)}' style='width:30px;height:20px;margin-right:10px;' />" if flag_path.exists() else ""
    st.markdown(f"<div class='country-card'>{flag_html}<b>{row['Country Label']}</b>: {row['Pollution']:.2f} µg/m³</div>", unsafe_allow_html=True)
st.markdown("</div></div>", unsafe_allow_html=True)

# Show professional cards - HIGHEST pollution
st.markdown("<div class='overlay'><h3 style='text-align:center; color:#ff4c4c;'>Top 10 Countries with Highest Air Pollution (PM2.5 µg/m³)</h3>", unsafe_allow_html=True)
st.markdown("<div style='display:flex; justify-content:center; flex-wrap:wrap;'>", unsafe_allow_html=True)
for _, row in top_10_high.iterrows():
    flag_path = current_dir / "assets" / "flags" / f"{row['Country Code']}.png"
    flag_html = f"<img src='data:image/png;base64,{img_to_base64(flag_path)}' style='width:30px;height:20px;margin-right:10px;' />" if flag_path.exists() else ""
    st.markdown(f"<div class='country-card'>{flag_html}<b>{row['Country Label']}</b>: {row['Pollution']:.2f} µg/m³</div>", unsafe_allow_html=True)
st.markdown("</div></div>", unsafe_allow_html=True)

# ================================
# METRICS (horizontal example)
# ================================
st.markdown("<div class='overlay'><h3 style='text-align:center;'>Global Key Metrics</h3></div>", unsafe_allow_html=True)
metrics = {
    "Cities Monitored": len(df_pm25['City'].unique()),
    "Countries Monitored": len(df_pm25['Country Label'].unique()),
    "Average PM2.5": round(df_pm25['Value'].mean(),2),
    "Maximum PM2.5": round(df_pm25['Value'].max(),2),
}
cols = st.columns(len(metrics))
for i,(k,v) in enumerate(metrics.items()):
    cols[i].metric(k,v)

# ================================
# STATUS
# ================================
st.markdown(f"<div class='status'>Last updated: {datetime.now().strftime('%I:%M %p')}</div>", unsafe_allow_html=True)
