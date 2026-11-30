import os
import requests

GEO_API_KEY = os.getenv("GEOAPI_KEY")
LOC_IQ_KEY = os.getenv("LOC_IQ_KEY")

def obtener_datos_geograficos(lugar):
    headers = {'Authorization': f'Bearer {LOC_IQ_KEY}'}
    print(f"Buscando datos de {lugar}...")
    return {"lugar": lugar, "coordenadas": "0,0"}

def generar_guion(datos):
    print("Redactando guion impactante...")
    return f"Documental sobre {datos['lugar']}."

if __name__ == "__main__":
    datos = obtener_datos_geograficos("Zimbabue")
    print(generar_guion(datos))
