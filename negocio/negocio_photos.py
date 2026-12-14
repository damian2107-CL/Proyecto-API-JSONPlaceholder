"""Operaciones de negocio para photos de JSONPlaceholder."""

import requests
from prettytable import PrettyTable

from auxiliares.urls import photos_url


def _respuesta_exitosa(respuesta):
    return 200 <= respuesta.status_code < 300


def get_photos(tabla: PrettyTable):
    """Obtiene todas las fotografías."""

    try:
        respuesta = requests.get(photos_url, timeout=20)

        if _respuesta_exitosa(respuesta) and respuesta.content:

            tabla.field_names = [
                'Id', 'Id Álbum', 'Título', 'URL', 'Miniatura'
            ]

            tabla.max_width = {
                'Id': 10,
                'Id Álbum': 10,
                'Título': 40,
                'URL': 50,
                'Miniatura': 50
            }

            for photo in respuesta.json():
                tabla.add_row([
                    photo['id'],
                    photo['albumId'],
                    photo['title'],
                    photo['url'],
                    photo['thumbnailUrl']
                ])

        elif _respuesta_exitosa(respuesta):
            print('La API no devolvió fotografías.')

        else:
            print('No se pudieron obtener las fotografías.')

    except requests.RequestException as error:
        print(f'Error de conexión: {error}')

    return tabla


def get_photo_by_id(photo_id):
    """Obtiene una fotografía por su ID."""

    try:
        respuesta = requests.get(
            f'{photos_url}/{photo_id}',
            timeout=10
        )

        if _respuesta_exitosa(respuesta) and respuesta.content:
            return respuesta.json()

        print('No se pudo obtener la fotografía.')

    except requests.RequestException as error:
        print(f'Error de conexión: {error}')

    return None


def post_photos(album_id, title, url, thumbnail_url):
    """Crea una fotografía."""

    photo = {
        'albumId': album_id,
        'title': title,
        'url': url,
        'thumbnailUrl': thumbnail_url
    }

    try:
        respuesta = requests.post(
            photos_url,
            json=photo,
            timeout=10
        )

        if _respuesta_exitosa(respuesta):
            print('Fotografía creada con éxito.')

            if respuesta.content:
                print(respuesta.json())

        else:
            print('No se pudo crear la fotografía.')

    except requests.RequestException as error:
        print(f'Error de conexión: {error}')


def update_photo(photo_id, album_id, title, url, thumbnail_url):
    """Actualiza una fotografía."""

    photo = {
        'albumId': album_id,
        'title': title,
        'url': url,
        'thumbnailUrl': thumbnail_url
    }

    try:
        respuesta = requests.put(
            f'{photos_url}/{photo_id}',
            json=photo,
            timeout=10
        )

        if _respuesta_exitosa(respuesta):
            print('Fotografía actualizada con éxito.')

            if respuesta.content:
                print(respuesta.json())

        else:
            print('No se pudo actualizar la fotografía.')

    except requests.RequestException as error:
        print(f'Error de conexión: {error}')


def delete_photo(photo_id):
    """Elimina una fotografía."""

    try:
        respuesta = requests.delete(
            f'{photos_url}/{photo_id}',
            timeout=10
        )

        if _respuesta_exitosa(respuesta):
            print(f'Fotografía {photo_id} eliminada con éxito.')

        else:
            print('No se pudo eliminar la fotografía.')

    except requests.RequestException as error:
        print(f'Error de conexión: {error}')