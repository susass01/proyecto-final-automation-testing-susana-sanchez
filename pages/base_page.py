"""Clase base con las acciones comunes a todas las páginas."""

from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from utils.config import TIEMPO_ESPERA
from utils.logger import obtener_logger

LOGGER = obtener_logger("BasePage")


class BasePage:
    """Encapsula las interacciones genéricas con Selenium."""

    def __init__(self, driver):
        self.driver = driver
        self.espera = WebDriverWait(driver, TIEMPO_ESPERA)

    def abrir(self, url):
        """Navega a una URL."""
        LOGGER.info("Abriendo URL: %s", url)
        self.driver.get(url)

    def esperar_visible(self, localizador):
        """Espera a que un elemento sea visible y lo devuelve."""
        LOGGER.debug("Esperando elemento visible: %s", localizador)
        return self.espera.until(EC.visibility_of_element_located(localizador))

    def esperar_todos_presentes(self, localizador):
        """Espera a que existan elementos y devuelve la lista."""
        LOGGER.debug("Esperando elementos presentes: %s", localizador)
        return self.espera.until(EC.presence_of_all_elements_located(localizador))

    def esperar_url_contiene(self, fragmento):
        """Espera a que la URL contenga un fragmento."""
        LOGGER.info("Esperando que la URL contenga: %s", fragmento)
        return self.espera.until(EC.url_contains(fragmento))

    def hacer_click(self, localizador):
        """Espera a que el elemento sea clickeable y hace click."""
        LOGGER.info("Click en: %s", localizador)
        self.espera.until(EC.element_to_be_clickable(localizador)).click()

    def escribir(self, localizador, texto, sensible=False):
        """Limpia el campo y escribe el texto. Si es sensible, no se registra."""
        valor_log = "********" if sensible else repr(texto)
        LOGGER.info("Escribiendo %s en: %s", valor_log, localizador)
        campo = self.esperar_visible(localizador)
        campo.clear()
        campo.send_keys(texto)

    def obtener_texto(self, localizador):
        """Devuelve el texto de un elemento visible."""
        texto = self.esperar_visible(localizador).text
        LOGGER.info("Texto obtenido de %s: %r", localizador, texto)
        return texto

    def url_actual(self):
        """Devuelve la URL actual del navegador."""
        return self.driver.current_url