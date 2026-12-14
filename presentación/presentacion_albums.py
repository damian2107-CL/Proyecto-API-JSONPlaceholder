"""Interfaz de usuario para las operaciones de albums."""

from prettytable import PrettyTable, HRuleStyle

from negocio.negocio_albums import (
    get_albums,
    get_album_by_id,
    post_albums,
    update_album,
    delete_album
)


def _solicitar_entero(mensaje):
    """Solicita un número entero válido."""

    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print('Ingrese un número entero válido.')


def _solicitar_id_album():
    """Solicita un ID de álbum entre 1 y 100."""

    while True:
        album_id = _solicitar_entero(
            'Ingrese ID del álbum [1-100]: '
        )

        if 1 <= album_id <= 100:
            return album_id

        print('El ID del álbum debe estar entre 1 y 100.')


def _solicitar_id_usuario():
    """Solicita un ID de usuario entre 1 y 10."""

    while True:
        user_id = _solicitar_entero(
            'Ingrese ID de usuario [1-10]: '
        )

        if 1 <= user_id <= 10:
            return user_id

        print('El ID de usuario debe estar entre 1 y 10.')


def obtener_albums():
    """Consulta todos los álbumes."""

    tabla = PrettyTable(hrules=HRuleStyle.ALL)

    tabla = get_albums(tabla)

    if len(tabla.rows) > 0:
        print(tabla)


def obtener_album_por_id():
    """Consulta un álbum por su ID."""

    album_id = _solicitar_id_album()

    album = get_album_by_id(album_id)

    if album is None:
        return

    tabla = PrettyTable(hrules=HRuleStyle.ALL)

    tabla.field_names = [
        'Id', 'Id Usuario', 'Título'
    ]

    tabla.add_row([
        album['id'],
        album['userId'],
        album['title']
    ])

    print(tabla)


def crear_album():
    """Solicita los datos para crear un álbum."""

    user_id = _solicitar_id_usuario()

    titulo = input('Título del álbum: ')

    post_albums(user_id, titulo)


def actualizar_album():
    """Solicita los datos para actualizar un álbum."""

    album_id = _solicitar_id_album()

    user_id = _solicitar_id_usuario()

    titulo = input('Nuevo título del álbum: ')

    update_album(album_id, user_id, titulo)


def eliminar_album():
    """Solicita el ID del álbum que se eliminará."""

    album_id = _solicitar_id_album()

    delete_album(album_id)