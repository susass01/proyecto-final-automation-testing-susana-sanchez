# Proyecto Final - Framework de Automatización de Pruebas

![Pruebas automatizadas](https://github.com/susass01/proyecto-final-automation-testing-susana-sanchez/actions/workflows/tests.yml/badge.svg)

## Propósito del proyecto
Framework de automatización de pruebas que combina pruebas de **UI** sobre
[saucedemo.com](https://www.saucedemo.com) (Selenium WebDriver) y pruebas de **API**
sobre [JSONPlaceholder](https://jsonplaceholder.typicode.com) (Requests). Aplica el
patrón **Page Object Model**, parametrización con datos externos, capturas
automáticas de fallos, logging, reportes HTML e integración continua con GitHub Actions.

## Tecnologías utilizadas
- Python 3
- Pytest (framework de testing)
- Selenium WebDriver (pruebas de UI)
- Requests (pruebas de API)
- pytest-html (reportes HTML)
- Git y GitHub (control de versiones, trabajo con ramas)
- GitHub Actions (CI/CD)

## Estructura del proyecto
```
├── .github/workflows/tests.yml   pipeline de GitHub Actions
├── data/                         datos de prueba externos (CSV y JSON)
├── pages/                        Page Objects (una clase por página)
│   ├── base_page.py              acciones comunes (esperas, click, escribir)
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── cart_page.py
│   └── checkout_page.py
├── tests/
│   ├── UI/                       tests de interfaz con Selenium
│   └── API/                      tests de API con Requests
├── utils/
│   ├── config.py                 URLs, rutas y tiempos
│   ├── data_reader.py            lectura de CSV y JSON
│   ├── logger.py                 logger del framework
│   └── screenshots.py            captura de pantalla en fallos
├── reports/                      reportes HTML
├── screenshots/                  capturas de tests fallidos
├── logs/                         log de ejecución (se genera al correr)
├── conftest.py                   fixtures y hooks de pytest
├── pytest.ini                    configuración de pytest y logging
└── requirements.txt
```

## Instalación de dependencias
Requisitos: Python 3.10 o superior y Google Chrome instalado.

1. Clonar el repositorio:
   ```
   git clone https://github.com/susass01/proyecto-final-automation-testing-susana-sanchez.git
   cd proyecto-final-automation-testing-susana-sanchez
   ```
2. Crear y activar un entorno virtual:
   ```
   python -m venv venv
   venv\Scripts\activate
   ```
   En Mac/Linux: `source venv/bin/activate`
3. Instalar las dependencias:
   ```
   python -m pip install -r requirements.txt
   ```

## Cómo ejecutar las pruebas
Todas las pruebas:
```
python -m pytest tests -v
```
Solo UI o solo API:
```
python -m pytest tests/UI -v
python -m pytest tests/API -v
```
Solo las pruebas parametrizadas:
```
python -m pytest tests/UI -v -k "parametrizado"
```
Con reporte HTML:
```
python -m pytest tests -v --html=reports/reporte.html --self-contained-html
```
Sin ventana de Chrome (modo headless, el que usa GitHub Actions):
```
$env:HEADLESS = "1"      (PowerShell)
export HEADLESS=1        (Mac/Linux)
```

## Casos de prueba
**UI (16 ejecuciones)**

| Test | Qué valida |
|------|-----------|
| `test_login_exitoso` | Login válido y redirección al inventario |
| `test_login_credenciales_invalidas` | Escenario negativo: mensaje de error |
| `test_catalogo_muestra_productos` | Productos con nombre y precio |
| `test_agregar_producto_al_carrito` | Contador e ítem en el carrito |
| `test_checkout_completo` | Flujo de compra hasta la confirmación |
| `test_checkout_sin_datos_muestra_error` | Escenario negativo: formulario vacío |
| `test_login_parametrizado` | 6 usuarios leídos de `data/login_data.csv` |
| `test_checkout_parametrizado` | 4 conjuntos leídos de `data/checkout_data.json` |

**API (9 ejecuciones)**

| Test | Qué valida |
|------|-----------|
| `test_get_post_existente` | GET: código 200 y estructura del JSON |
| `test_get_lista_de_posts` | GET: listado de 100 posts |
| `test_get_post_inexistente_devuelve_404` | Escenario de error: 404 |
| `test_post_crear_recurso` | POST: código 201 y contenido |
| `test_delete_recurso` | DELETE: código 200 |
| `test_encadenamiento_usuario_posts_y_creacion` | Peticiones encadenadas |
| `test_get_usuarios_parametrizado` | GET con 3 usuarios distintos |

Los tests son independientes: cada test de UI abre su propio navegador.

## Cómo interpretar los reportes generados
- **Reporte HTML (`reports/reporte.html`):** abrirlo en el navegador. Arriba muestra
  el resumen (cantidad de tests pasados, fallados y duración total). En la tabla,
  cada fila indica el test, su resultado (`Passed` / `Failed`) y su duración.
  Al hacer clic en un test fallido se despliega el error y, en los tests de UI,
  la **captura de pantalla** del momento del fallo.
- **Capturas (`screenshots/`):** se generan solas cuando falla un test de UI. El
  nombre incluye fecha, hora y test: `AAAAMMDD_HHMMSS_nombre_del_test.png`.
- **Log (`logs/ejecucion.log`):** registra el inicio y resultado de cada test, las
  acciones sobre las páginas y cada petición de API con su código de respuesta. Si un
  test falla, el log muestra el motivo. Las contraseñas no se registran.
- **GitHub Actions:** en la pestaña *Actions* de GitHub, cada ejecución tiene
  una sección *Artifacts* con `reportes-de-pruebas`, que contiene los reportes,
  las capturas y los logs.

## Autora
Susana Sanchez