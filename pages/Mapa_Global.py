import streamlit as st
import pandas as pd
import folium
from streamlit_folium import st_folium
import requests  # Para API opcional
from folium.plugins import MarkerCluster

# ================================
# CUSTOM PROFESSIONAL CSS
# ================================
custom_css = """
<style>
/* ===== Global Background ===== */
body {
    background: url('https://images.unsplash.com/photo-1606611540010-cd21464e6601?auto=format&fit=crop&w=1950&q=80') no-repeat center center fixed;
    background-size: cover;
    font-family: 'Poppins', sans-serif;
}

/* ===== Titles ===== */
h1, h2, h3, h4 {
    color: #ffffff;
    text-shadow: 1px 1px 3px rgba(0,0,0,0.7);
}

/* ===== Streamlit Buttons ===== */
.stButton>button {
    background-color: #0b3d91;
    color: white;
    border-radius: 8px;
    padding: 0.5em 1.2em;
    font-weight: 600;
    transition: all 0.3s ease;
}
.stButton>button:hover {
    background-color: #1565c0;
    transform: scale(1.05);
}

/* ===== Cards ===== */
.stDataFrame, .element-container {
    background-color: rgba(255,255,255,0.9) !important;
    border-radius: 12px;
    padding: 10px;
}

/* ===== Sidebar ===== */
[data-testid="stSidebar"] {
    background-color: rgba(255, 255, 255, 0.85);
}

/* ===== Tooltips & Map ===== */
.leaflet-popup-content-wrapper {
    font-family: 'Poppins', sans-serif;
    font-size: 14px;
}

/* ===== Legend ===== */
.custom-legend {
    background-color: rgba(255,255,255,0.9);
    border: 2px solid #0b3d91;
    border-radius: 10px;
    padding: 12px;
    box-shadow: 0 4px 12px rgba(0,0,0,0.25);
    font-size: 14px;
}
.custom-legend b {
    color: #0b3d91;
}
</style>
"""
st.markdown(custom_css, unsafe_allow_html=True)

# ================================
# LOAD SIMULATED DATA (EXPANDED)
# ================================
df_country = pd.DataFrame({
    "ADM0_A3": ["BGD","IND","NPL","QAT","PAK","COD","BDI","RWA","GNQ","CMR","COG","IRQ","MNG","BOL","MMR","CHN","LSO","UGA","SAU","SLV","GAB","PER","GTM","NGA"],
    "Nombre": ["Bangladesh","India","Nepal","Qatar","Pakistan","Democratic Republic of the Congo","Burundi","Rwanda","Equatorial Guinea","Cameroon","Republic of the Congo","Iraq","Mongolia","Bolivia","Myanmar","China","Lesotho","Uganda","Saudi Arabia","El Salvador","Gabon","Peru","Guatemala","Nigeria"],
    "Contaminacion": [59.59,45.53,43.10,43.08,42.79,37.62,37.44,36.71,36.16,35.84,35.13,35.66,33.11,32.59,31.50,30.99,30.66,30.59,30.25,30.17,28.21,28.03,27.64,27.52],
    "Area_km2": [147570,3287263,147181,11586,881913,2344858,27834,26338,28051,475442,342000,438317,1564116,1098581,676578,9596961,30355,241038,2149690,21041,267668,1285216,108889,923768]
})

df_points = pd.DataFrame({
    "Ciudad": ["Nueva Delhi","Lahore","Dhaka","Katmandú","Doha","Kinshasa","Gitega","Kigali","Malabo","Yaundé","Brazzaville","Bagdad","Ulaanbaatar","La Paz","Yangon","Pekín","Maseru","Kampala","Riad","San Salvador","Libreville","Lima","Ciudad de Guatemala","Lagos","Mumbai","Karachi","Ho Chi Minh","Jakarta","Manila","Bangkok"],
    "Latitud": [28.61,31.52,23.81,27.72,25.28,-4.44,-3.43,-1.94,3.75,3.85,-4.26,33.31,47.89,-16.50,16.85,39.90,-29.32,0.31,24.71,13.69,0.42,-12.05,14.63,6.52,19.08,24.86,10.76,-6.21,14.60,13.76],
    "Longitud": [77.21,74.36,90.41,85.32,51.53,15.27,29.93,30.06,8.78,11.52,15.28,44.36,106.92,-68.12,96.17,116.41,27.48,32.58,46.68,-89.19,9.45,-77.04,-90.52,3.38,72.88,67.00,106.70,106.85,120.98,100.50],
    "Contaminacion": [48.20,45.10,52.30,40.50,41.80,38.70,36.90,37.20,35.40,34.80,35.50,36.90,34.20,33.10,32.40,31.50,29.80,31.20,30.70,29.90,28.50,27.80,28.20,27.00,46.80,44.20,25.40,26.10,24.70,23.90],
    "Pais": ["IND","PAK","BGD","NPL","QAT","COD","BDI","RWA","GNQ","CMR","COG","IRQ","MNG","BOL","MMR","CHN","LSO","UGA","SAU","SLV","GAB","PER","GTM","NGA","IND","PAK","VNM","IDN","PHL","THA"]
})

# ================================
# SIDEBAR SEARCH
# ================================
st.sidebar.header("🔎 Advanced Search")
options = sorted(list(df_country["Nombre"].unique()) + list(df_points["Ciudad"].unique()))
selection = st.sidebar.selectbox("Select country or city:", ["All"] + options)

# Opcional: cargar de API
try:
    response = requests.get("http://localhost:8000/air_quality/live", timeout=5)
    if response.status_code == 200:
        api_data = pd.DataFrame(response.json())
        df_points = api_data
        st.sidebar.success("Datos cargados desde API")
except:
    st.sidebar.info("Usando datos simulados (API no disponible)")

# ================================
# CREATE MAP BASED ON SELECTION
# ================================
if selection != "All":
    if selection in df_country["Nombre"].values:
        df_country_filter = df_country[df_country["Nombre"]==selection]
        df_points_filter = df_points[df_points["Pais"].isin(df_country_filter["ADM0_A3"])]
        center = df_points_filter[["Latitud","Longitud"]].mean().values.tolist() if not df_points_filter.empty else [20,0]
        m = folium.Map(location=center, zoom_start=5, tiles="cartodbpositron")
    elif selection in df_points["Ciudad"].values:
        df_points_filter = df_points[df_points["Ciudad"]==selection]
        df_country_filter = df_country[df_country["ADM0_A3"].isin(df_points_filter["Pais"])]
        center = df_points_filter[["Latitud","Longitud"]].values[0].tolist()
        m = folium.Map(location=center, zoom_start=8, tiles="cartodbpositron")
else:
    df_points_filter = df_points.copy()
    df_country_filter = df_country.copy()
    m = folium.Map(location=[20,0], zoom_start=2, tiles="cartodbpositron")

# ================================
# ADD CITY MARKERS
# ================================
cluster = MarkerCluster().add_to(m)
for _, row in df_points_filter.iterrows():
    color = "red" if row["Contaminacion"]>35 else "orange" if row["Contaminacion"]>20 else "green"
    folium.CircleMarker(
        location=[row["Latitud"], row["Longitud"]],
        radius=6,
        color=color,
        fill=True,
        fill_color=color,
        fill_opacity=0.7,
        tooltip=f"{row['Ciudad']}, {row['Pais']} ({row['Contaminacion']} µg/m³)",
        popup=f"Ciudad: {row['Ciudad']}<br>País: {row['Pais']}<br>PM2.5: {row['Contaminacion']} µg/m³"
    ).add_to(cluster)

# ================================
# CUSTOM LEGEND
# ================================
legend_html = """
<div class="custom-legend">
<b>🌍 PM2.5 Legend</b><br>
<span style="color:green;">■</span> Low (0-20)<br>
<span style="color:orange;">■</span> Moderate (21-35)<br>
<span style="color:red;">■</span> High (>35)<br>
</div>
"""
m.get_root().html.add_child(folium.Element(legend_html))

# ================================
# DISPLAY MAP
# ================================
st.title("🌍 Global Air Quality Map")
st_folium(m, width=1200, height=650)

# ================================
# FILTERED DATA TABLE
# ================================
st.write("### 📊 Filtered Data")
if not df_points_filter.empty:
    st.dataframe(df_points_filter[["Ciudad","Pais","Contaminacion"]])
else:
    st.info("No results found for your search.")

# Botón para regresar
if st.button("🏠 Back to Home"):
    st.switch_page("streamlit_app.py")
