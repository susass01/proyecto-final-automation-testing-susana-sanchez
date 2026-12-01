"""Page Object de la página del carrito."""

from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CartPage(BasePage):
    """Acciones y elementos de la pantalla del carrito."""

    ITEMS_CARRITO = (By.CLASS_NAME, "cart_item")
    NOMBRE_ITEM = (By.CLASS_NAME, "inventory_item_name")
    BOTON_CHECKOUT = (By.ID, "checkout")

    def obtener_nombres_items(self):
        """Devuelve la lista de nombres de los productos en el carrito."""
        self.esperar_visible(self.ITEMS_CARRITO)
        elementos = self.driver.find_elements(*self.NOMBRE_ITEM)
        return [elemento.text for elemento in elementos]

    def ir_a_checkout(self):
        """Presiona el botón Checkout."""
        self.hacer_click(self.BOTON_CHECKOUT)
        self.esperar_url_contiene("/checkout-step-one.html")