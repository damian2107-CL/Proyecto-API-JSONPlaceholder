"""Operaciones de negocio para comments de JSONPlaceholder."""

import requests
from prettytable import PrettyTable

from auxiliares.urls import comments_url


def _respuesta_exitosa(respuesta):
    return 200 <= respuesta.status_code < 300


def get_comments(tabla: PrettyTable):
    """Obtiene todos los comentarios."""

    try:
        respuesta = requests.get(comments_url, timeout=10)

        if _respuesta_exitosa(respuesta) and respuesta.content:
            tabla.field_names = [
                'Id', 'Id Post', 'Nombre', 'Email', 'Comentario'
            ]

            tabla.max_width = {
                'Id': 10,
                'Id Post': 10,
                'Nombre': 30,
                'Email': 30,
                'Comentario': 60
            }

            for comment in respuesta.json():
                tabla.add_row([
                    comment['id'],
                    comment['postId'],
                    comment['name'],
                    comment['email'],
                    comment['body']
                ])

        elif _respuesta_exitosa(respuesta):
            print('La API no devolvió comentarios.')
        else:
            print('No se pudieron obtener los comentarios.')

    except requests.RequestException as error:
        print(f'Error de conexión: {error}')

    return tabla


def get_comment_by_id(comment_id):
    """Obtiene un comentario por su ID."""

    try:
        respuesta = requests.get(
            f'{comments_url}/{comment_id}',
            timeout=10
        )

        if _respuesta_exitosa(respuesta) and respuesta.content:
            return respuesta.json()

        print('No se pudo obtener el comentario.')

    except requests.RequestException as error:
        print(f'Error de conexión: {error}')

    return None


def post_comments(post_id, name, email, body):
    """Crea un comentario."""

    comment = {
        'postId': post_id,
        'name': name,
        'email': email,
        'body': body
    }

    try:
        respuesta = requests.post(
            comments_url,
            json=comment,
            timeout=10
        )

        if _respuesta_exitosa(respuesta):
            print('Comentario creado con éxito.')

            if respuesta.content:
                print(respuesta.json())
        else:
            print('No se pudo crear el comentario.')

    except requests.RequestException as error:
        print(f'Error de conexión: {error}')


def update_comment(comment_id, post_id, name, email, body):
    """Actualiza un comentario."""

    comment = {
        'postId': post_id,
        'name': name,
        'email': email,
        'body': body
    }

    try:
        respuesta = requests.put(
            f'{comments_url}/{comment_id}',
            json=comment,
            timeout=10
        )

        if _respuesta_exitosa(respuesta):
            print('Comentario actualizado con éxito.')

            if respuesta.content:
                print(respuesta.json())
        else:
            print('No se pudo actualizar el comentario.')

    except requests.RequestException as error:
        print(f'Error de conexión: {error}')


def delete_comment(comment_id):
    """Elimina un comentario."""

    try:
        respuesta = requests.delete(
            f'{comments_url}/{comment_id}',
            timeout=10
        )

        if _respuesta_exitosa(respuesta):
            print(f'Comentario {comment_id} eliminado con éxito.')
        else:
            print('No se pudo eliminar el comentario.')

    except requests.RequestException as error:
        print(f'Error de conexión: {error}')