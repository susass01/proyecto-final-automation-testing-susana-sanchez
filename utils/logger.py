"""Logger del framework: un logger con nombre por cada módulo."""

import logging


def obtener_logger(nombre):
    """Devuelve un logger identificado"""
    return logging.getLogger(f"framework.{nombre}")