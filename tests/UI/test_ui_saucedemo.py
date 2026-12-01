"""Casos de prueba de UI para saucedemo.com usando Page Object Model."""

from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


def test_login_exitoso(inventory_page):
    """TC-UI-01: login válido redirige al inventario."""
    assert "/inventory.html" in inventory_page.url_actual()
    assert inventory_page.obtener_titulo_seccion() == "Products"


def test_login_credenciales_invalidas(login_page):
    """TC-UI-02 (negativo): credenciales inválidas muestran mensaje de error."""
    login_page.iniciar_sesion("usuario_inexistente", "clave_incorrecta")
    mensaje = login_page.obtener_mensaje_error()
    assert "Username and password do not match" in mensaje
    assert "/inventory.html" not in login_page.url_actual()


def test_catalogo_muestra_productos(inventory_page):
    """TC-UI-03: el catálogo muestra productos con nombre y precio."""
    assert inventory_page.cantidad_productos() > 0
    nombre = inventory_page.obtener_nombre_primer_producto()
    precio = inventory_page.obtener_precio_primer_producto()
    assert nombre != ""
    assert precio.startswith("$")


def test_agregar_producto_al_carrito(driver, inventory_page):
    """TC-UI-04: agregar un producto incrementa el contador y aparece en el carrito."""
    nombre_esperado = inventory_page.obtener_nombre_primer_producto()
    inventory_page.agregar_primer_producto()
    assert inventory_page.obtener_contador_carrito() == "1"

    inventory_page.ir_al_carrito()
    nombres_en_carrito = CartPage(driver).obtener_nombres_items()
    assert nombres_en_carrito == [nombre_esperado]


def test_checkout_completo(driver, inventory_page):
    """TC-UI-05: flujo completo de compra hasta la confirmación."""
    inventory_page.agregar_primer_producto()
    inventory_page.ir_al_carrito()

    CartPage(driver).ir_a_checkout()
    checkout = CheckoutPage(driver)
    checkout.completar_datos("Susana", "Sanchez", "1000")
    checkout.finalizar_compra()

    assert "Thank you" in checkout.obtener_mensaje_compra_ok()


def test_checkout_sin_datos_muestra_error(driver, inventory_page):
    """TC-UI-06 (negativo): checkout con formulario vacío muestra error."""
    inventory_page.agregar_primer_producto()
    inventory_page.ir_al_carrito()

    CartPage(driver).ir_a_checkout()
    checkout = CheckoutPage(driver)
    checkout.completar_datos("", "", "")

    assert "First Name is required" in checkout.obtener_mensaje_error()