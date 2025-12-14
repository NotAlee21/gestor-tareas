"""
Módulo gestor.
Contiene las funciones principales para administrar las tareas.
"""

from datetime import datetime
from tabulate import tabulate
from colorama import Fore, Style


def agregar_tarea(tareas):
    """Agrega una nueva tarea a la lista."""
    titulo = input("Título de la tarea: ")
    descripcion = input("Descripción: ")

    tarea = {
        "id": len(tareas) + 1,
        "titulo": titulo,
        "descripcion": descripcion,
        "estado": "Pendiente",
        "fecha_creacion": datetime.now().strftime("%d/%m/%Y %H:%M")
    }

    tareas.append(tarea)
    print(Fore.GREEN + "Tarea agregada correctamente." + Style.RESET_ALL)


def listar_tareas(tareas):
    """Muestra todas las tareas en formato tabla."""
    if not tareas:
        print("No hay tareas registradas.")
        return

    tabla = []
    for tarea in tareas:
        tabla.append([
            tarea["id"],
            tarea["titulo"],
            tarea["estado"],
            tarea["fecha_creacion"]
        ])

    print(tabulate(tabla, headers=["ID", "Título", "Estado", "Fecha"], tablefmt="grid"))


def completar_tarea(tareas):
    """Marca una tarea como completada."""
    try:
        tarea_id = int(input("Ingrese el ID de la tarea a completar: "))
        for tarea in tareas:
            if tarea["id"] == tarea_id:
                tarea["estado"] = "Completada"
                print(Fore.BLUE + "Tarea completada." + Style.RESET_ALL)
                return
        print("No se encontró una tarea con ese ID.")
    except ValueError:
        print("Debe ingresar un número válido.")


def eliminar_tarea(tareas):
    """Elimina una tarea por ID."""
    try:
        tarea_id = int(input("Ingrese el ID de la tarea a eliminar: "))
        for tarea in tareas:
            if tarea["id"] == tarea_id:
                tareas.remove(tarea)
                print(Fore.RED + "Tarea eliminada." + Style.RESET_ALL)
                return
        print("No se encontró una tarea con ese ID.")
    except ValueError:
        print("Debe ingresar un número válido.")
