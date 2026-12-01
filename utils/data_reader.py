"""Lectura de datos de prueba desde archivos externos (CSV y JSON)."""

import csv
import json

from utils.config import RUTA_DATOS


def leer_csv(nombre_archivo):
    """Lee un CSV de la carpeta data/ y devuelve una lista de diccionarios."""
    ruta = RUTA_DATOS / nombre_archivo
    with open(ruta, newline="", encoding="utf-8") as archivo:
        return list(csv.DictReader(archivo))


def leer_json(nombre_archivo):
    """Lee un JSON de la carpeta data/ y devuelve su contenido."""
    ruta = RUTA_DATOS / nombre_archivo
    with open(ruta, encoding="utf-8") as archivo:
        return json.load(archivo)