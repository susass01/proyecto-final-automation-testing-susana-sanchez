"""Fixtures compartidos por todos los tests."""

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.screenshots import guardar_screenshot

USUARIO_VALIDO = "standard_user"
PASSWORD_VALIDO = "secret_sauce"


@pytest.fixture
def driver():
    """Abre un Chrome nuevo para cada test y lo cierra al terminar."""
    opciones = Options()
    opciones.add_argument("--incognito")
    opciones.add_argument("--start-maximized")
    opciones.add_experimental_option("prefs", {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.password_manager_leak_detection": False,
    })
    navegador = webdriver.Chrome(options=opciones)
    yield navegador
    navegador.quit()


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
    """Si un test de UI falla, guarda un screenshot y lo asocia al test."""
    resultado = yield
    reporte = resultado.get_result()

    if reporte.when == "call" and reporte.failed:
        driver = item.funcargs.get("driver")
        if driver is not None:
            ruta = guardar_screenshot(driver, item.name)
            # Se guarda para que el reporte HTML la incluya
            reporte.screenshot = str(ruta)