"""Operaciones de negocio para albums de JSONPlaceholder."""

import requests
from prettytable import PrettyTable

from auxiliares.urls import albums_url


def _respuesta_exitosa(respuesta):
    return 200 <= respuesta.status_code < 300


def get_albums(tabla: PrettyTable):
    """Obtiene todos los álbumes."""

    try:
        respuesta = requests.get(albums_url, timeout=10)

        if _respuesta_exitosa(respuesta) and respuesta.content:

            tabla.field_names = [
                'Id', 'Id Usuario', 'Título'
            ]

            tabla.max_width = {
                'Id': 10,
                'Id Usuario': 10,
                'Título': 50
            }

            for album in respuesta.json():
                tabla.add_row([
                    album['id'],
                    album['userId'],
                    album['title']
                ])

        elif _respuesta_exitosa(respuesta):
            print('La API no devolvió álbumes.')

        else:
            print('No se pudieron obtener los álbumes.')

    except requests.RequestException as error:
        print(f'Error de conexión: {error}')

    return tabla


def get_album_by_id(album_id):
    """Obtiene un álbum por ID."""

    try:
        respuesta = requests.get(
            f'{albums_url}/{album_id}',
            timeout=10
        )

        if _respuesta_exitosa(respuesta) and respuesta.content:
            return respuesta.json()

        print('No se pudo obtener el álbum.')

    except requests.RequestException as error:
        print(f'Error de conexión: {error}')

    return None


def post_albums(user_id, title):
    """Crea un álbum."""

    album = {
        'userId': user_id,
        'title': title
    }

    try:
        respuesta = requests.post(
            albums_url,
            json=album,
            timeout=10
        )

        if _respuesta_exitosa(respuesta):
            print('Álbum creado con éxito.')

            if respuesta.content:
                print(respuesta.json())

        else:
            print('No se pudo crear el álbum.')

    except requests.RequestException as error:
        print(f'Error de conexión: {error}')


def update_album(album_id, user_id, title):
    """Actualiza un álbum."""

    album = {
        'userId': user_id,
        'title': title
    }

    try:
        respuesta = requests.put(
            f'{albums_url}/{album_id}',
            json=album,
            timeout=10
        )

        if _respuesta_exitosa(respuesta):
            print('Álbum actualizado con éxito.')

            if respuesta.content:
                print(respuesta.json())

        else:
            print('No se pudo actualizar el álbum.')

    except requests.RequestException as error:
        print(f'Error de conexión: {error}')


def delete_album(album_id):
    """Elimina un álbum."""

    try:
        respuesta = requests.delete(
            f'{albums_url}/{album_id}',
            timeout=10
        )

        if _respuesta_exitosa(respuesta):
            print(f'Álbum {album_id} eliminado con éxito.')

        else:
            print('No se pudo eliminar el álbum.')

    except requests.RequestException as error:
        print(f'Error de conexión: {error}')