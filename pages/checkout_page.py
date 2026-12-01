"""Page Object del proceso de checkout (datos, resumen y confirmación)."""

from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CheckoutPage(BasePage):
    """Acciones y elementos de las pantallas de checkout."""

    CAMPO_NOMBRE = (By.ID, "first-name")
    CAMPO_APELLIDO = (By.ID, "last-name")
    CAMPO_CODIGO_POSTAL = (By.ID, "postal-code")
    BOTON_CONTINUAR = (By.ID, "continue")
    BOTON_FINALIZAR = (By.ID, "finish")
    MENSAJE_ERROR = (By.CSS_SELECTOR, "[data-test='error']")
    MENSAJE_COMPRA_OK = (By.CLASS_NAME, "complete-header")

    def completar_datos(self, nombre, apellido, codigo_postal):
        """Completa el formulario de datos del comprador y continúa."""
        self.escribir(self.CAMPO_NOMBRE, nombre)
        self.escribir(self.CAMPO_APELLIDO, apellido)
        self.escribir(self.CAMPO_CODIGO_POSTAL, codigo_postal)
        self.hacer_click(self.BOTON_CONTINUAR)

    def finalizar_compra(self):
        """Presiona Finish en el resumen de la compra."""
        self.esperar_url_contiene("/checkout-step-two.html")
        self.hacer_click(self.BOTON_FINALIZAR)
        self.esperar_url_contiene("/checkout-complete.html")

    def obtener_mensaje_error(self):
        """Devuelve el mensaje de error del formulario."""
        return self.obtener_texto(self.MENSAJE_ERROR)

    def obtener_mensaje_compra_ok(self):
        """Devuelve el mensaje de confirmación de la compra."""
        return self.obtener_texto(self.MENSAJE_COMPRA_OK)