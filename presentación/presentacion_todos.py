"""Interfaz de usuario para las operaciones de todos."""

from prettytable import PrettyTable, HRuleStyle

from negocio.negocio_todos import (
    get_todos,
    get_todo_by_id,
    post_todos,
    update_todo,
    delete_todo
)


def _solicitar_entero(mensaje):
    """Solicita un número entero válido."""

    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print('Ingrese un número entero válido.')


def _solicitar_id_todo():
    """Solicita un ID de tarea entre 1 y 200."""

    while True:
        todo_id = _solicitar_entero(
            'Ingrese ID de la tarea [1-200]: '
        )

        if 1 <= todo_id <= 200:
            return todo_id

        print('El ID de la tarea debe estar entre 1 y 200.')


def _solicitar_id_usuario():
    """Solicita un ID de usuario entre 1 y 10."""

    while True:
        user_id = _solicitar_entero(
            'Ingrese ID de usuario [1-10]: '
        )

        if 1 <= user_id <= 10:
            return user_id

        print('El ID de usuario debe estar entre 1 y 10.')


def _solicitar_completada():
    """Solicita el estado de la tarea."""

    while True:
        print('\nEstado de la tarea:')
        print('1. Completada')
        print('2. Pendiente')

        opcion = input(
            'Seleccione una opción [1-2]: '
        ).strip()

        if opcion == '1':
            return True

        elif opcion == '2':
            return False

        else:
            print('Opción no válida. Intente nuevamente.')


def obtener_todos():
    """Consulta todas las tareas."""

    tabla = PrettyTable(hrules=HRuleStyle.ALL)

    tabla = get_todos(tabla)

    if len(tabla.rows) > 0:
        print(tabla)


def obtener_todo_por_id():
    """Consulta una tarea por ID."""

    todo_id = _solicitar_id_todo()

    tarea = get_todo_by_id(todo_id)

    if tarea is None:
        return

    tabla = PrettyTable(hrules=HRuleStyle.ALL)

    tabla.field_names = [
        'Id', 'Id Usuario', 'Título', 'Completada'
    ]

    tabla.add_row([
        tarea['id'],
        tarea['userId'],
        tarea['title'],
        tarea['completed']
    ])

    print(tabla)


def crear_todo():
    """Solicita los datos para crear una tarea."""

    user_id = _solicitar_id_usuario()

    titulo = input('Título de la tarea: ')

    completada = _solicitar_completada()

    post_todos(user_id, titulo, completada)


def actualizar_todo():
    """Solicita los datos para actualizar una tarea."""

    todo_id = _solicitar_id_todo()

    user_id = _solicitar_id_usuario()

    titulo = input('Nuevo título de la tarea: ')

    completada = _solicitar_completada()

    update_todo(
        todo_id,
        user_id,
        titulo,
        completada
    )


def eliminar_todo():
    """Solicita el ID de la tarea que se eliminará."""

    todo_id = _solicitar_id_todo()

    delete_todo(todo_id)