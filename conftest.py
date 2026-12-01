"""Fixtures compartidos por todos los tests."""

import pytest
import base64
import os
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.screenshots import guardar_screenshot
from utils.logger import obtener_logger
from pytest_html import extras

LOGGER = obtener_logger("conftest")

USUARIO_VALIDO = "standard_user"
PASSWORD_VALIDO = "secret_sauce"


@pytest.fixture
def driver():
    """Abre un Chrome nuevo para cada test y lo cierra al terminar."""
    opciones = Options()
    opciones.add_argument("--incognito")
    opciones.add_argument("--start-maximized")
        # En CI (GitHub Actions) no hay pantalla: Chrome corre sin ventana
    if os.getenv("HEADLESS") == "1":
        opciones.add_argument("--headless=new")
        opciones.add_argument("--no-sandbox")
        opciones.add_argument("--disable-dev-shm-usage")
        opciones.add_argument("--window-size=1920,1080")
    opciones.add_experimental_option("prefs", {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.password_manager_leak_detection": False,
    })
    navegador = webdriver.Chrome(options=opciones)
    yield navegador
    navegador.quit()

@pytest.fixture(autouse=True)
def registrar_inicio_test(request):
    """Deja constancia en el log de cuándo empieza cada test."""
    LOGGER.info("===== INICIO: %s =====", request.node.name)
    yield

@pytest.fixture
def login_page(driver):
    """Página de login ya abierta."""
    pagina = LoginPage(driver)
    pagina.abrir_pagina()
    return pagina


@pytest.fixture
def inventory_page(driver, login_page):
    """Sesión iniciada con usuario válido, parado en el inventario."""
    login_page.iniciar_sesion(USUARIO_VALIDO, PASSWORD_VALIDO)
    pagina = InventoryPage(driver)
    pagina.esta_en_inventario()
    return pagina


@pytest.fixture
def cart_page(driver):
    return CartPage(driver)


@pytest.fixture
def checkout_page(driver):
    return CheckoutPage(driver)

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Registra el resultado de cada test; si un test de UI falla, guarda y adjunta un screenshot."""
    resultado = yield
    reporte = resultado.get_result()

    if reporte.when == "call":
        LOGGER.info(
            "RESULTADO: %s -> %s (%.2fs)",
            item.name, reporte.outcome.upper(), reporte.duration,
        )
        if reporte.failed:
            motivo = call.excinfo.exconly() if call.excinfo else "desconocido"
            LOGGER.error("Motivo del fallo en %s: %s", item.name, motivo)
            driver = item.funcargs.get("driver")
            if driver is not None:
                ruta = guardar_screenshot(driver, item.name)
                LOGGER.error("Screenshot guardado: %s", ruta)
                # Se incrusta la imagen en el reporte HTML (base64)
                with open(ruta, "rb") as archivo:
                    imagen_base64 = base64.b64encode(archivo.read()).decode("utf-8")
                lista_extras = getattr(reporte, "extras", [])
                lista_extras.append(extras.image(imagen_base64))
                reporte.extras = lista_extras


def pytest_html_report_title(report):
    """Título que se muestra arriba del reporte HTML."""
    report.title = "Reporte de pruebas - Proyecto Final Automation Testing"