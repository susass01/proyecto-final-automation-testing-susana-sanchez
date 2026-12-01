"""Clase base con las acciones comunes a todas las páginas."""

from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from utils.config import TIEMPO_ESPERA


class BasePage:
    """Encapsula las interacciones genéricas con Selenium."""

    def __init__(self, driver):
        self.driver = driver
        self.espera = WebDriverWait(driver, TIEMPO_ESPERA)

    def abrir(self, url):
        """Navega a una URL."""
        self.driver.get(url)

    def esperar_visible(self, localizador):
        """Espera a que un elemento sea visible y lo devuelve."""
        return self.espera.until(EC.visibility_of_element_located(localizador))

    def esperar_todos_presentes(self, localizador):
        """Espera a que existan elementos y devuelve la lista."""
        return self.espera.until(EC.presence_of_all_elements_located(localizador))

    def esperar_url_contiene(self, fragmento):
        """Espera a que la URL contenga un fragmento."""
        return self.espera.until(EC.url_contains(fragmento))

    def hacer_click(self, localizador):
        """Espera a que el elemento sea clickeable y hace click."""
        self.espera.until(EC.element_to_be_clickable(localizador)).click()

    def escribir(self, localizador, texto):
        """Limpia el campo y escribe el texto indicado."""
        campo = self.esperar_visible(localizador)
        campo.clear()
        campo.send_keys(texto)

    def obtener_texto(self, localizador):
        """Devuelve el texto de un elemento visible."""
        return self.esperar_visible(localizador).text

    def url_actual(self):
        """Devuelve la URL actual del navegador."""
        return self.driver.current_url