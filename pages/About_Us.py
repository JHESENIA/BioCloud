import streamlit as st
from pathlib import Path

# ================================
# APPLY PROFESSIONAL CSS
# ================================
custom_css = """
<style>
/* ===== Global Styles ===== */
body {
    background: url('https://images.unsplash.com/photo-1581093588401-4a2e1e1ee8f7?auto=format&fit=crop&w=1950&q=80') no-repeat center center fixed;
    background-size: cover;
    font-family: 'Poppins', sans-serif;
}
h1,h2,h3,h4 {
    color: #ffffff;
    text-shadow: 1px 1px 3px rgba(0,0,0,0.6);
}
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
.card {
    background-color: rgba(255,255,255,0.85);
    border-radius: 15px;
    padding: 20px;
    margin: 15px 0;
    box-shadow: 0 4px 15px rgba(0,0,0,0.2);
}
.section-title {
    color: #f5f5f5;
    text-align: center;
    margin-bottom: 15px;
}
.section-content {
    color: #2c3e50;
    font-size: 16px;
}
</style>
"""
st.markdown(custom_css, unsafe_allow_html=True)

# ================================
# INITIALIZE SESSION STATE
# ================================
if "show_mission" not in st.session_state:
    st.session_state.show_mission = False
if "show_vision" not in st.session_state:
    st.session_state.show_vision = False

# ================================
# PAGE TITLE
# ================================
st.markdown("<h1 class='section-title'>About Us — BioCloud</h1>", unsafe_allow_html=True)

# ================================
# INTRODUCTION
# ================================
st.markdown("""
<div class='card section-content'>
Welcome to <b>BioCloud</b>, a dedicated team committed to improving air quality and environmental health through innovative technology. Our mission is to empower communities with real-time air quality data and predictive insights to foster a cleaner, healthier planet.
</div>
""", unsafe_allow_html=True)

# ================================
# TEAM
# ================================
st.markdown("<h2 class='section-title'>Our Team</h2>", unsafe_allow_html=True)
st.markdown("""
<div class='card section-content'>
We are a diverse group of scientists, developers, and environmental enthusiasts collaborating to address global air pollution challenges. Our expertise spans data science, geospatial analysis, and software engineering, enabling us to create impactful solutions.<br><br>
- <b>Lead Developer</b>: Oversees the development of the BioCloud platform.<br>
- <b>Data Scientist</b>: Analyzes air quality data and builds predictive models.<br>
- <b>Environmental Expert</b>: Provides insights into pollution trends and mitigation strategies.
</div>
""", unsafe_allow_html=True)

# ================================
# MISSION & VISION BUTTONS
# ================================
st.markdown("<h2 class='section-title'>Learn More About Our Purpose</h2>", unsafe_allow_html=True)
col1, col2 = st.columns(2)
with col1:
    if st.button("Mission"):
        st.session_state.show_mission = True
        st.session_state.show_vision = False
with col2:
    if st.button("Vision"):
        st.session_state.show_vision = True
        st.session_state.show_mission = False

# ================================
# MISSION & VISION CONTENT
# ================================
if st.session_state.show_mission:
    st.markdown("""
    <div class='card section-content'>
    <h3>Our Mission</h3>
    At BioCloud, our mission is to provide accessible, accurate air quality monitoring tools using NASA data and cutting-edge technology. We aim to:<br>
    - Empower communities with real-time pollution insights.<br>
    - Promote sustainable practices to improve environmental health.<br>
    - Bridge the gap between scientific data and public action.
    </div>
    """, unsafe_allow_html=True)
elif st.session_state.show_vision:
    st.markdown("""
    <div class='card section-content'>
    <h3>Our Vision</h3>
    Our vision at BioCloud is a world where every community has the resources to breathe clean air and combat climate change effectively. We strive to:<br>
    - Expand global access to air quality data.<br>
    - Foster innovation in environmental technology.<br>
    - Create a sustainable future for generations to come.
    </div>
    """, unsafe_allow_html=True)

# ================================
# HOW IT WORKS
# ================================
st.markdown("<h2 class='section-title'>How It Works</h2>", unsafe_allow_html=True)
st.markdown("""
<div class='card section-content'>
BioCloud leverages NASA satellite data and advanced machine learning to monitor air quality in real-time. Here's a quick overview:<br>
1. <b>Data Collection</b>: We gather atmospheric data from NASA sources.<br>
2. <b>Analysis</b>: Our algorithms process the data to identify pollution levels.<br>
3. <b>Visualization</b>: Interactive maps and charts are generated for users.<br>
4. <b>Prediction</b>: Machine learning models forecast future air quality trends.
</div>
""", unsafe_allow_html=True)

## ================================
# PROJECT FUNCTION (Actualizado con más info)
# ================================
st.markdown("<h2 class='section-title'>Project Function / Role</h2>", unsafe_allow_html=True)
st.markdown("""
<div class='card section-content'>
BioCloud serves as a critical tool for environmental awareness and decision-making. Its role includes:<br>
- Providing communities with actionable air quality insights.<br>
- Supporting policymakers with data-driven strategies to reduce pollution.<br>
- Encouraging global collaboration to combat climate change.<br>
- Exploring partnerships with universities, NGOs, and government agencies.<br>
- Establishing contacts with relevant institutions to support implementation.<br>
- Collaborating with environmental organizations to raise awareness and create initiatives.
</div>
""", unsafe_allow_html=True)

# ================================
# CONTACT
# ================================
st.markdown("<h2 class='section-title'>Get in Touch</h2>", unsafe_allow_html=True)
st.markdown("""
<div class='card section-content'>
We’d love to hear from you! For collaboration opportunities or feedback, please contact us at:<br>
- Email: biocloud.team@example.com<br>
- Follow us on <a href='https://BioKawsay.com' target='_blank'>X</a> for updates!
</div>
""", unsafe_allow_html=True)

# ================================
# TEAM LOGO
# ================================
current_dir = Path(__file__).parent.parent
logo_path = current_dir / "assets" / "logo_BioKawsay.png"

if logo_path.exists():
    st.image(logo_path, caption="Nuestro equipo BioCloud en acción", width='stretch')
else:
    st.warning(f"Logo no encontrado en {logo_path}")
