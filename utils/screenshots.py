"""Captura de pantallas cuando un test de UI falla."""

import re
from datetime import datetime

from utils.config import RUTA_SCREENSHOTS


def limpiar_nombre(nombre_test):
    """Reemplaza caracteres no válidos para nombres de archivo en Windows."""
    return re.sub(r"[^A-Za-z0-9_-]+", "_", nombre_test).strip("_")


def guardar_screenshot(driver, nombre_test):
    """Guarda un PNG con fecha/hora y nombre del test. Devuelve la ruta."""
    RUTA_SCREENSHOTS.mkdir(exist_ok=True)
    marca_tiempo = datetime.now().strftime("%Y%m%d_%H%M%S")
    ruta = RUTA_SCREENSHOTS / f"{marca_tiempo}_{limpiar_nombre(nombre_test)}.png"
    driver.save_screenshot(str(ruta))
    return ruta