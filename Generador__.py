import os
import requests

GEO_API_KEY = os.getenv("GEOAPI_KEY")
LOC_IQ_KEY = os.getenv("LOC_IQ_KEY")

def obtener_datos_geograficos(lugar):
    headers = {'Authorization': f'Bearer {LOC_IQ_KEY}'}
    print(f"Buscando datos de {lugar}...")
    # Aquí irá la llamada real a la API
    return {"lugar": lugar, "coordenadas": "0,0"}

def generar_guion(datos):
    print("Redactando guion impactante...")
    # Aquí irá la integración con IA para el guion
    return f"Documental sobre {datos['lugar']}."

if __name__ == "__main__":
    datos = obtener_datos_geograficos("Zimbabue")
    print(generar_guion(datos))
