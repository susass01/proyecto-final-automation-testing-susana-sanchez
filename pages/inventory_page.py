"""Page Object de la página de inventario (catálogo de productos)."""

from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class InventoryPage(BasePage):
    """Acciones y elementos de la pantalla de productos."""

    TITULO_SECCION = (By.CLASS_NAME, "title")
    PRODUCTOS = (By.CLASS_NAME, "inventory_item")
    NOMBRE_PRODUCTO = (By.CLASS_NAME, "inventory_item_name")
    PRECIO_PRODUCTO = (By.CLASS_NAME, "inventory_item_price")
    FILTRO_ORDEN = (By.CLASS_NAME, "product_sort_container")
    ICONO_CARRITO = (By.CLASS_NAME, "shopping_cart_link")
    CONTADOR_CARRITO = (By.CLASS_NAME, "shopping_cart_badge")
    BOTON_AGREGAR_PRIMERO = (By.CSS_SELECTOR, ".inventory_item button")

    def esta_en_inventario(self):
        """Espera la URL del inventario y devuelve True si se cargó."""
        self.esperar_url_contiene("/inventory.html")
        return True

    def obtener_titulo_seccion(self):
        """Devuelve el texto del encabezado ('Products')."""
        return self.obtener_texto(self.TITULO_SECCION)

    def cantidad_productos(self):
        """Devuelve cuántos productos hay en el catálogo."""
        return len(self.esperar_todos_presentes(self.PRODUCTOS))

    def obtener_nombre_primer_producto(self):
        """Devuelve el nombre del primer producto."""
        return self.esperar_todos_presentes(self.NOMBRE_PRODUCTO)[0].text

    def obtener_precio_primer_producto(self):
        """Devuelve el precio del primer producto."""
        return self.esperar_todos_presentes(self.PRECIO_PRODUCTO)[0].text

    def agregar_primer_producto(self):
        """Hace click en 'Add to cart' del primer producto."""
        self.hacer_click(self.BOTON_AGREGAR_PRIMERO)

    def obtener_contador_carrito(self):
        """Devuelve el número que muestra el ícono del carrito."""
        return self.obtener_texto(self.CONTADOR_CARRITO)

    def ir_al_carrito(self):
        """Abre la página del carrito."""
        self.hacer_click(self.ICONO_CARRITO)
        self.esperar_url_contiene("/cart.html")