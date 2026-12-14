"""Interfaz de usuario para las operaciones de photos."""

from prettytable import PrettyTable, HRuleStyle

from negocio.negocio_photos import (
    get_photos,
    get_photo_by_id,
    post_photos,
    update_photo,
    delete_photo
)


def _solicitar_entero(mensaje):
    """Solicita un número entero válido."""

    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print('Ingrese un número entero válido.')


def _solicitar_id_photo():
    """Solicita un ID de fotografía entre 1 y 5000."""

    while True:
        photo_id = _solicitar_entero(
            'Ingrese ID de la fotografía [1-5000]: '
        )

        if 1 <= photo_id <= 5000:
            return photo_id

        print('El ID debe estar entre 1 y 5000.')


def _solicitar_id_album():
    """Solicita un ID de álbum entre 1 y 100."""

    while True:
        album_id = _solicitar_entero(
            'Ingrese ID del álbum [1-100]: '
        )

        if 1 <= album_id <= 100:
            return album_id

        print('El ID del álbum debe estar entre 1 y 100.')


def obtener_photos():
    """Consulta todas las fotografías."""

    tabla = PrettyTable(hrules=HRuleStyle.ALL)

    tabla = get_photos(tabla)

    if len(tabla.rows) > 0:
        print(tabla)


def obtener_photo_por_id():
    """Consulta una fotografía por su ID."""

    photo_id = _solicitar_id_photo()

    photo = get_photo_by_id(photo_id)

    if photo is None:
        return

    tabla = PrettyTable(hrules=HRuleStyle.ALL)

    tabla.field_names = [
        'Id', 'Id Álbum', 'Título', 'URL', 'Miniatura'
    ]

    tabla.max_width = {
        'Título': 40,
        'URL': 50,
        'Miniatura': 50
    }

    tabla.add_row([
        photo['id'],
        photo['albumId'],
        photo['title'],
        photo['url'],
        photo['thumbnailUrl']
    ])

    print(tabla)


def crear_photo():
    """Solicita los datos para crear una fotografía."""

    album_id = _solicitar_id_album()

    titulo = input('Título de la fotografía: ')

    url = input('URL de la fotografía: ')

    miniatura = input('URL de la miniatura: ')

    post_photos(album_id, titulo, url, miniatura)


def actualizar_photo():
    """Solicita los datos para actualizar una fotografía."""

    photo_id = _solicitar_id_photo()

    album_id = _solicitar_id_album()

    titulo = input('Nuevo título de la fotografía: ')

    url = input('Nueva URL de la fotografía: ')

    miniatura = input('Nueva URL de la miniatura: ')

    update_photo(
        photo_id,
        album_id,
        titulo,
        url,
        miniatura
    )


def eliminar_photo():
    """Solicita el ID de la fotografía que se eliminará."""

    photo_id = _solicitar_id_photo()

    delete_photo(photo_id)