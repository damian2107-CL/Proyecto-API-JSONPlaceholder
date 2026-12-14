"""Operaciones de negocio para todos de JSONPlaceholder."""

import requests
from prettytable import PrettyTable

from auxiliares.urls import todos_url


def _respuesta_exitosa(respuesta):
    return 200 <= respuesta.status_code < 300


def get_todos(tabla: PrettyTable):
    """Obtiene todas las tareas."""

    try:
        respuesta = requests.get(todos_url, timeout=10)

        if _respuesta_exitosa(respuesta) and respuesta.content:

            tabla.field_names = [
                'Id', 'Id Usuario', 'Título', 'Completada'
            ]

            tabla.max_width = {
                'Id': 10,
                'Id Usuario': 10,
                'Título': 50,
                'Completada': 15
            }

            for tarea in respuesta.json():
                tabla.add_row([
                    tarea['id'],
                    tarea['userId'],
                    tarea['title'],
                    tarea['completed']
                ])

        elif _respuesta_exitosa(respuesta):
            print('La API no devolvió tareas.')

        else:
            print('No se pudieron obtener las tareas.')

    except requests.RequestException as error:
        print(f'Error de conexión: {error}')

    return tabla


def get_todo_by_id(todo_id):
    """Obtiene una tarea por ID."""

    try:
        respuesta = requests.get(
            f'{todos_url}/{todo_id}',
            timeout=10
        )

        if _respuesta_exitosa(respuesta) and respuesta.content:
            return respuesta.json()

        print('No se pudo obtener la tarea.')

    except requests.RequestException as error:
        print(f'Error de conexión: {error}')

    return None


def post_todos(user_id, title, completed):
    """Crea una tarea."""

    tarea = {
        'userId': user_id,
        'title': title,
        'completed': completed
    }

    try:
        respuesta = requests.post(
            todos_url,
            json=tarea,
            timeout=10
        )

        if _respuesta_exitosa(respuesta):
            print('Tarea creada con éxito.')

            if respuesta.content:
                print(respuesta.json())

        else:
            print('No se pudo crear la tarea.')

    except requests.RequestException as error:
        print(f'Error de conexión: {error}')


def update_todo(todo_id, user_id, title, completed):
    """Actualiza una tarea."""

    tarea = {
        'userId': user_id,
        'title': title,
        'completed': completed
    }

    try:
        respuesta = requests.put(
            f'{todos_url}/{todo_id}',
            json=tarea,
            timeout=10
        )

        if _respuesta_exitosa(respuesta):
            print('Tarea actualizada con éxito.')

            if respuesta.content:
                print(respuesta.json())

        else:
            print('No se pudo actualizar la tarea.')

    except requests.RequestException as error:
        print(f'Error de conexión: {error}')


def delete_todo(todo_id):
    """Elimina una tarea."""

    try:
        respuesta = requests.delete(
            f'{todos_url}/{todo_id}',
            timeout=10
        )

        if _respuesta_exitosa(respuesta):
            print(f'Tarea {todo_id} eliminada con éxito.')

        else:
            print('No se pudo eliminar la tarea.')

    except requests.RequestException as error:
        print(f'Error de conexión: {error}')