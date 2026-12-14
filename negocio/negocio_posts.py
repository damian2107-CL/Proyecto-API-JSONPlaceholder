
"""Operaciones de negocio para el recurso posts de JSONPlaceholder."""

import requests
from prettytable import PrettyTable

from auxiliares.urls import posts_url


def _respuesta_exitosa(respuesta):
    """Indica si el código HTTP corresponde a una respuesta exitosa."""
    return 200 <= respuesta.status_code < 300


def get_posts(tabla: PrettyTable):
    """Carga las publicaciones en la tabla recibida y la devuelve."""

    try:
        respuesta = requests.get(posts_url, timeout=10)

        if _respuesta_exitosa(respuesta) and respuesta.content:
            tabla.field_names = ['Id', 'Id Usuario', 'Título', 'Contenido']
            tabla.max_width = {
                'Id': 10,
                'Id Usuario': 10,
                'Título': 30,
                'Contenido': 100
            }

            for post in respuesta.json():
                tabla.add_row([
                    post['id'],
                    post['userId'],
                    post['title'],
                    post['body']
                ])

        elif _respuesta_exitosa(respuesta):
            print('La API no devolvió publicaciones.')
        else:
            print('No se pudieron obtener las publicaciones.')

    except requests.RequestException as error:
        print(f'Error de conexión: {error}')

    return tabla


def get_post_by_id(post_id):
    """Obtiene y devuelve una publicación por su ID."""

    try:
        respuesta = requests.get(
            f'{posts_url}/{post_id}',
            timeout=10
        )

        if _respuesta_exitosa(respuesta) and respuesta.content:
            return respuesta.json()

        if _respuesta_exitosa(respuesta):
            print(f'La API no devolvió la publicación {post_id}.')
        else:
            print(f'No se pudo obtener la publicación {post_id}.')

    except requests.RequestException as error:
        print(f'Error de conexión: {error}')

    return None


def post_posts(userId, title, body):
    """Crea una publicación asociada al usuario indicado."""

    post = {
        'userId': userId,
        'title': title,
        'body': body
    }

    try:
        respuesta = requests.post(
            posts_url,
            json=post,
            timeout=10
        )

        if _respuesta_exitosa(respuesta):
            print('Publicación creada con éxito:')
            if respuesta.content:
                print(f'Info de la publicación: {respuesta.json()}')
        else:
            print('No se pudo crear la publicación.')

    except requests.RequestException as error:
        print(f'Error de conexión: {error}')


def update_post(post_id, user_id, title, body):
    """Actualiza los datos de una publicación existente."""

    post = {
        'userId': user_id,
        'title': title,
        'body': body
    }

    try:
        respuesta = requests.put(
            f'{posts_url}/{post_id}',
            json=post,
            timeout=10
        )

        if _respuesta_exitosa(respuesta):
            print('Publicación actualizada con éxito:')
            if respuesta.content:
                print(f'Info de la publicación: {respuesta.json()}')
        else:
            print('No se pudo actualizar la publicación.')

    except requests.RequestException as error:
        print(f'Error de conexión: {error}')


def delete_post(post_id):
    """Elimina la publicación indicada por su ID."""

    try:
        respuesta = requests.delete(
            f'{posts_url}/{post_id}',
            timeout=10
        )

        if _respuesta_exitosa(respuesta):
            print(f'Publicación {post_id} eliminada con éxito.')
        else:
            print('No se pudo eliminar la publicación.')

    except requests.RequestException as error:
        print(f'Error de conexión: {error}')
