import os
import requests

GEO_API_KEY = os.getenv("GEOAPI_KEY")
LOC_IQ_KEY = os.getenv("LOC_IQ_KEY")

def obtener_datos_geograficos(lugar):
    # Conexión a las APIs
    print(f"Consultando datos para: {lugar}")
    return {"lugar": lugar}

def generar_guion(datos):
    # Aquí irá la lógica de generación
    return "Guion final generado."

if __name__ == "__main__":
    datos = obtener_datos_geograficos("Zimbabue")
    print(generar_guion(datos))
