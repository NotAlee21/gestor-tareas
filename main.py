"""
Archivo principal del Gestor de Tareas.
Desde aquí se muestra el menú y se controla la interacción
con el usuario.
"""

from gestor import (
    agregar_tarea,
    listar_tareas,
    completar_tarea,
    eliminar_tarea
)
from utils import cargar_tareas, guardar_tareas


def mostrar_menu():
    """Muestra el menú principal del programa."""
    print("\n--- GESTOR DE TAREAS ---")
    print("1. Agregar tarea")
    print("2. Listar tareas")
    print("3. Marcar tarea como completada")
    print("4. Eliminar tarea")
    print("5. Salir")


def main():
    """Función principal del programa."""
    tareas = cargar_tareas()

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            agregar_tarea(tareas)
            guardar_tareas(tareas)

        elif opcion == "2":
            listar_tareas(tareas)

        elif opcion == "3":
            completar_tarea(tareas)
            guardar_tareas(tareas)

        elif opcion == "4":
            eliminar_tarea(tareas)
            guardar_tareas(tareas)

        elif opcion == "5":
            print("Saliendo del programa...")
            break

        else:
            print("Opción inválida. Intente nuevamente.")


if __name__ == "__main__":
    main()
