"""Configuración central del framework."""

from pathlib import Path

# Rutas base del proyecto
RAIZ_PROYECTO = Path(__file__).resolve().parent.parent
RUTA_DATOS = RAIZ_PROYECTO / "data"
RUTA_REPORTES = RAIZ_PROYECTO / "reports"
RUTA_SCREENSHOTS = RAIZ_PROYECTO / "screenshots"
RUTA_LOGS = RAIZ_PROYECTO / "logs"

# Configuración de UI
URL_BASE_UI = "https://www.saucedemo.com"
TIEMPO_ESPERA = 10  # segundos máximos de espera explícita

# Configuración de API
URL_BASE_API = "https://jsonplaceholder.typicode.com"
TIMEOUT_API = 10  # segundos