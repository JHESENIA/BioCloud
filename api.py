from fastapi import FastAPI
from pydantic import BaseModel
import pandas as pd
import random
from datetime import datetime

app = FastAPI()

# Simulación de datos iniciales (similar a los de Streamlit)
df_country = pd.DataFrame({
    "ADM0_A3": ["PER", "BRA", "USA", "CHN", "IND", "ESP", "FRA", "RUS"],
    "Nombre": ["Peru", "Brazil", "USA", "China", "India", "Spain", "France", "Russia"],
    "Contaminacion": [35, 50, 42, 90, 85, 20, 25, 60]
})

df_points = pd.DataFrame({
    "Ciudad": ["Lima", "São Paulo", "New York", "Beijing", "Delhi", "Madrid", "Paris", "Moscow"],
    "Latitud": [-12.0464, -23.5505, 40.7128, 39.9042, 28.7041, 40.4168, 48.8566, 55.7558],
    "Longitud": [-77.0428, -46.6333, -74.0060, 116.4074, 77.1025, -3.7038, 2.3522, 37.6173],
    "Contaminacion": [40, 55, 38, 95, 88, 22, 28, 62],
    "Pais": ["PER", "BRA", "USA", "CHN", "IND", "ESP", "FRA", "RUS"]
})

# Modelo Pydantic para validar datos de entrada (opcional)
class LocationRequest(BaseModel):
    location: str

# Endpoint raíz
@app.get("/")
def read_root():
    return {"message": "Welcome to BioCloud API - Air Quality Data", "timestamp": datetime.now().isoformat()}

# Endpoint para obtener datos de contaminación por país
@app.get("/air_quality/country/{country_code}")
def get_country_air_quality(country_code: str):
    country_data = df_country[df_country["ADM0_A3"] == country_code.upper()]
    if not country_data.empty:
        return {"country": country_data["Nombre"].values[0], "contamination": country_data["Contaminacion"].values[0], "unit": "µg/m³"}
    return {"error": "Country not found"}

# Endpoint para obtener datos de contaminación por ciudad
@app.get("/air_quality/city/{city_name}")
def get_city_air_quality(city_name: str):
    city_data = df_points[df_points["Ciudad"].str.lower() == city_name.lower()]
    if not city_data.empty:
        return {"city": city_data["Ciudad"].values[0], "country": city_data["Pais"].values[0], "contamination": city_data["Contaminacion"].values[0], "unit": "µg/m³", "lat": city_data["Latitud"].values[0], "lon": city_data["Longitud"].values[0]}
    return {"error": "City not found"}

# Endpoint para obtener datos globales (promedio)
@app.get("/air_quality/global")
def get_global_air_quality():
    global_avg = df_country["Contaminacion"].mean()
    return {"global_average_contamination": global_avg, "unit": "µg/m³", "timestamp": datetime.now().isoformat()}

# Endpoint para simular datos en tiempo real (con variación aleatoria)
@app.get("/air_quality/live")
def get_live_air_quality():
    live_data = df_points.copy()
    live_data["Contaminacion"] = live_data["Contaminacion"] + random.uniform(-5, 5)  # Simula variación
    return live_data.to_dict(orient="records")

# Ejemplo de endpoint con solicitud POST (opcional)
@app.post("/air_quality/query")
def query_air_quality(location: LocationRequest):
    if location.location.lower() in df_points["Ciudad"].str.lower().values:
        city_data = df_points[df_points["Ciudad"].str.lower() == location.location.lower()]
        return {"city": city_data["Ciudad"].values[0], "contamination": city_data["Contaminacion"].values[0], "unit": "µg/m³"}
    elif location.location.lower() in df_country["Nombre"].str.lower().values:
        country_data = df_country[df_country["Nombre"].str.lower() == location.location.lower()]
        return {"country": country_data["Nombre"].values[0], "contamination": country_data["Contaminacion"].values[0], "unit": "µg/m³"}
    return {"error": "Location not found"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)