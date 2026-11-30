import os
import requests

GEO_API_KEY = os.getenv("GEOAPI_KEY")
LOC_IQ_KEY = os.getenv("LOC_IQ_KEY")

def obtener_datos_geograficos(lugar):
    # Aquí irá la conexión a la API
    print(f"Obteniendo datos de {lugar}...")
    return {"lugar": lugar, "info": "Datos de prueba"}

def generar_guion(datos):
    print("Generando guion impactante...")
    return "Guion del documental..."

if __name__ == "__main__":
    datos = obtener_datos_geograficos("Zimbabue")
    guion = generar_guion(datos)
    print(guion)
