"""Casos de prueba de API para JSONPlaceholder usando Requests."""

import pytest
import requests

from utils.config import TIMEOUT_API, URL_BASE_API
from utils.logger import obtener_logger

LOGGER = obtener_logger("API")


def _registrar_respuesta(respuesta, *args, **kwargs):
    """Hook de Requests: registra método, URL y código de cada petición."""
    LOGGER.info(
        "%s %s -> %s (%.0f ms)",
        respuesta.request.method,
        respuesta.request.url,
        respuesta.status_code,
        respuesta.elapsed.total_seconds() * 1000,
    )


@pytest.fixture
def sesion_api():
    """Sesión HTTP reutilizable que registra cada petición y se cierra al terminar."""
    sesion = requests.Session()
    sesion.headers.update({"Accept": "application/json"})
    sesion.hooks["response"].append(_registrar_respuesta)
    yield sesion
    sesion.close()


def test_get_post_existente(sesion_api):
    """TC-API-01 (GET): un post existente devuelve 200 y la estructura esperada."""
    respuesta = sesion_api.get(f"{URL_BASE_API}/posts/1", timeout=TIMEOUT_API)

    assert respuesta.status_code == 200
    datos = respuesta.json()
    assert set(datos.keys()) == {"userId", "id", "title", "body"}
    assert datos["id"] == 1
    assert isinstance(datos["title"], str) and datos["title"] != ""


def test_get_lista_de_posts(sesion_api):
    """TC-API-02 (GET): el listado devuelve 100 posts con campos válidos."""
    respuesta = sesion_api.get(f"{URL_BASE_API}/posts", timeout=TIMEOUT_API)

    assert respuesta.status_code == 200
    posts = respuesta.json()
    assert isinstance(posts, list)
    assert len(posts) == 100
    assert all("id" in post and "title" in post for post in posts)


def test_get_post_inexistente_devuelve_404(sesion_api):
    """TC-API-03 (GET, negativo): un post que no existe devuelve 404."""
    respuesta = sesion_api.get(f"{URL_BASE_API}/posts/99999", timeout=TIMEOUT_API)

    assert respuesta.status_code == 404
    assert respuesta.json() == {}


def test_post_crear_recurso(sesion_api):
    """TC-API-04 (POST): crear un post devuelve 201 con los datos enviados."""
    nuevo_post = {"title": "Post de prueba", "body": "Contenido de prueba", "userId": 1}

    respuesta = sesion_api.post(
        f"{URL_BASE_API}/posts", json=nuevo_post, timeout=TIMEOUT_API
    )

    assert respuesta.status_code == 201
    datos = respuesta.json()
    assert datos["title"] == nuevo_post["title"]
    assert datos["body"] == nuevo_post["body"]
    assert datos["userId"] == nuevo_post["userId"]
    assert "id" in datos


def test_delete_recurso(sesion_api):
    """TC-API-05 (DELETE): eliminar un post devuelve 200."""
    respuesta = sesion_api.delete(f"{URL_BASE_API}/posts/1", timeout=TIMEOUT_API)

    assert respuesta.status_code == 200
    assert respuesta.json() == {}


def test_encadenamiento_usuario_posts_y_creacion(sesion_api):
    """TC-API-06 (encadenado): cada petición usa un dato de la anterior."""
    # Paso 1: obtener un usuario y quedarnos con su id
    resp_usuario = sesion_api.get(f"{URL_BASE_API}/users/1", timeout=TIMEOUT_API)
    assert resp_usuario.status_code == 200
    id_usuario = resp_usuario.json()["id"]

    # Paso 2: con ese id, pedir los posts de ese usuario
    resp_posts = sesion_api.get(
        f"{URL_BASE_API}/posts", params={"userId": id_usuario}, timeout=TIMEOUT_API
    )
    assert resp_posts.status_code == 200
    posts = resp_posts.json()
    assert len(posts) > 0
    assert all(post["userId"] == id_usuario for post in posts)

    # Paso 3: crear un post nuevo a nombre de ese mismo usuario
    resp_creacion = sesion_api.post(
        f"{URL_BASE_API}/posts",
        json={"title": "Encadenado", "body": "Creado tras consultar", "userId": id_usuario},
        timeout=TIMEOUT_API,
    )
    assert resp_creacion.status_code == 201
    assert resp_creacion.json()["userId"] == id_usuario


@pytest.mark.parametrize("id_usuario", [1, 2, 3])
def test_get_usuarios_parametrizado(sesion_api, id_usuario):
    """TC-API-07 (GET parametrizado): varios usuarios tienen email y nombre."""
    respuesta = sesion_api.get(
        f"{URL_BASE_API}/users/{id_usuario}", timeout=TIMEOUT_API
    )

    assert respuesta.status_code == 200
    datos = respuesta.json()
    assert datos["id"] == id_usuario
    assert "@" in datos["email"]
    assert datos["name"] != ""