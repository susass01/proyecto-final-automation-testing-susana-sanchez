"""Page Object de la página de login de saucedemo.com."""

from selenium.webdriver.common.by import By

from pages.base_page import BasePage
from utils.config import URL_BASE_UI


class LoginPage(BasePage):
    """Acciones y elementos de la pantalla de login."""

    # Localizadores: viven aquí, no en los tests
    CAMPO_USUARIO = (By.ID, "user-name")
    CAMPO_PASSWORD = (By.ID, "password")
    BOTON_LOGIN = (By.ID, "login-button")
    MENSAJE_ERROR = (By.CSS_SELECTOR, "[data-test='error']")

    def abrir_pagina(self):
        """Abre la página de login."""
        self.abrir(URL_BASE_UI)

    def iniciar_sesion(self, usuario, password):
        """Completa las credenciales y presiona el botón de login."""
        self.escribir(self.CAMPO_USUARIO, usuario)
        self.escribir(self.CAMPO_PASSWORD, password)
        self.hacer_click(self.BOTON_LOGIN)

    def obtener_mensaje_error(self):
        """Devuelve el texto del mensaje de error mostrado."""
        return self.obtener_texto(self.MENSAJE_ERROR)