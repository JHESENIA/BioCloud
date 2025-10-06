import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# ================================
# LOAD SIMULATED DATA
# ================================
df_country = pd.DataFrame({
    "ADM0_A3": ["PER", "BRA", "USA", "CHN", "IND", "ESP", "FRA", "RUS"],
    "Nombre": ["Peru", "Brazil", "USA", "China", "India", "Spain", "France", "Russia"],
    "Contaminacion": [35, 50, 42, 90, 85, 20, 25, 60],
    "Area_km2": [1285216, 8515767, 9833517, 9596961, 3287263, 505990, 643801, 17098242]
})

df_points = pd.DataFrame({
    "Ciudad": ["Lima", "São Paulo", "New York", "Beijing", "Delhi", "Madrid", "Paris", "Moscow"],
    "Latitud": [-12.0464, -23.5505, 40.7128, 39.9042, 28.7041, 40.4168, 48.8566, 55.7558],
    "Longitud": [-77.0428, -46.6333, -74.0060, 116.4074, 77.1025, -3.7038, 2.3522, 37.6173],
    "Contaminacion": [40, 55, 38, 95, 88, 22, 28, 62],
    "Pais": ["PER", "BRA", "USA", "CHN", "IND", "ESP", "FRA", "RUS"]
})

# ================================
# SIDEBAR CUSTOM PREDICTION
# ================================
st.sidebar.header("📈 Custom Prediction")
pred_option = st.sidebar.selectbox("Select city or country to predict:", ["Global Average"] + list(df_points["Ciudad"].unique()) + list(df_country["Nombre"].unique()))

# Determinar el país para la predicción
if pred_option == "Global Average":
    country_name = "Global Average"
elif pred_option in df_points["Ciudad"].values:
    pais = df_points[df_points["Ciudad"] == pred_option]["Pais"].values[0]
    country_name = df_country[df_country["ADM0_A3"] == pais]["Nombre"].values[0]
else:
    country_name = pred_option

# ================================
# SIMPLE FUTURE PREDICTION
# ================================
st.title("🔮 Predictions")
st.write(f"### 🔮 Simulated Future Pollution Prediction for {country_name}")

if not df_country.empty:
    # Simulate history (2015-2024)
    years_hist = np.arange(2015, 2025)
    values_hist = df_country["Contaminacion"].mean() + np.random.randn(10) * 5

    # Fit polynomial curve
    coef = np.polyfit(years_hist, values_hist, 2)
    poly = np.poly1d(coef)

    # Prediction 2025-2030
    years_future = np.arange(2025, 2031)
    predictions = poly(years_future)

    # Plot
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.plot(years_hist, values_hist, "bo-", label="Historical")
    ax.plot(years_future, predictions, "r--", label="Prediction")
    ax.set_title(f"PM2.5 Pollution Trend for {country_name}")
    ax.set_xlabel("Year")
    ax.set_ylabel("Pollution Level (µg/m³)")
    ax.legend()
    st.pyplot(fig)
else:
    st.info("⚠️ Not enough data to generate predictions.")

# ================================
# PREDICTION BY CITY OR COUNTRY
# ================================
st.write(f"### 🔮 Custom Prediction for {country_name}")

if pred_option == "Global Average":
    base_val = df_country["Contaminacion"].mean()
elif pred_option in df_points["Ciudad"].values:
    base_val = df_points.loc[df_points["Ciudad"] == pred_option, "Contaminacion"].values[0]
elif pred_option in df_country["Nombre"].values:
    base_val = df_country.loc[df_country["Nombre"] == pred_option, "Contaminacion"].values[0]
else:
    base_val = df_country["Contaminacion"].mean()

# Simulate history with noise
years_hist2 = np.arange(2015, 2025)
values_hist2 = base_val + np.random.randn(10) * 5

# Fit polynomial degree 2
coef2 = np.polyfit(years_hist2, values_hist2, 2)
poly2 = np.poly1d(coef2)

# Prediction 2025-2030
years_future2 = np.arange(2025, 2031)
predictions2 = poly2(years_future2)

# Plot
fig2, ax2 = plt.subplots(figsize=(8, 4))
ax2.plot(years_hist2, values_hist2, "bo-", label="Historical")
ax2.plot(years_future2, predictions2, "r--", label="Prediction")
ax2.set_title(f"Pollution Trend - {pred_option}")
ax2.set_xlabel("Year")
ax2.set_ylabel("Pollution Level (µg/m³)")
ax2.legend()
st.pyplot(fig2)

# Calcular porcentaje de aumento en los últimos 5 años (2020-2024)
value_start = values_hist2[5]  # 2020
value_end = values_hist2[9]    # 2024
if value_start != 0:
    percent_change = ((value_end - value_start) / abs(value_start)) * 100
    change_text = "aumento" if percent_change > 0 else "disminución"
    st.write(f"Porcentaje de {change_text} en contaminación en los últimos 5 años: {abs(percent_change):.2f}%")
else:
    st.write("No se puede calcular el porcentaje debido a valor inicial cero.")

# Calcular número de microcápsulas necesarias
safe_level = 5  # µg/m³ (nivel seguro según WHO)
microcapsules_per_kg = 1000  # Cada microcápsula remueve 1 g de PM2.5 (hipotético)

if pred_option == "Global Average":
    total_excess_kg = 0
    for _, row in df_country.iterrows():
        reduction = max(0, row['Contaminacion'] - safe_level)
        area_m2 = row['Area_km2'] * 1e6
        volume_m3 = area_m2 * 1000  # Altura atmosférica de 1 km (hipotético)
        excess_ug = reduction * volume_m3
        excess_kg = excess_ug / 1e9
        total_excess_kg += excess_kg
    num_microcapsules = total_excess_kg * microcapsules_per_kg
    st.write(f"Se necesitarían aproximadamente {int(num_microcapsules):,} microcápsulas para purificar el aire a nivel global.")
else:
    if pred_option in df_points["Ciudad"].values:
        pais = df_points.loc[df_points["Ciudad"] == pred_option, "Pais"].values[0]
        country_row = df_country[df_country["ADM0_A3"] == pais].iloc[0]
    elif pred_option in df_country["Nombre"].values:
        country_row = df_country[df_country["Nombre"] == pred_option].iloc[0]
    
    reduction = max(0, country_row['Contaminacion'] - safe_level)
    area_m2 = country_row['Area_km2'] * 1e6
    volume_m3 = area_m2 * 1000
    excess_ug = reduction * volume_m3
    excess_kg = excess_ug / 1e9
    num_microcapsules = excess_kg * microcapsules_per_kg
    st.write(f"Se necesitarían aproximadamente {int(num_microcapsules):,} microcápsulas para purificar el aire de {country_name}.")

# Botón para regresar
if st.button("🏠 Back to Home"):
    st.switch_page("streamlit_app.py")