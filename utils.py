"""
Funciones auxiliares para carga y guardado de tareas.
"""

import json
import os

RUTA_ARCHIVO = "data/tareas.json"


def cargar_tareas():
    """Carga las tareas desde un archivo JSON."""
    if not os.path.exists(RUTA_ARCHIVO):
        return []

    try:
        with open(RUTA_ARCHIVO, "r", encoding="utf-8") as archivo:
            return json.load(archivo)
    except json.JSONDecodeError:
        return []


def guardar_tareas(tareas):
    """Guarda las tareas en un archivo JSON."""
    os.makedirs("data", exist_ok=True)
    with open(RUTA_ARCHIVO, "w", encoding="utf-8") as archivo:
        json.dump(tareas, archivo, indent=4, ensure_ascii=False)
