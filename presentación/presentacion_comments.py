"""Interfaz de usuario para las operaciones de comments."""

from prettytable import PrettyTable, HRuleStyle

from negocio.negocio_comments import (
    get_comments,
    get_comment_by_id,
    post_comments,
    update_comment,
    delete_comment
)


def _solicitar_entero(mensaje):
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print('Ingrese un número entero válido.')


def _solicitar_id_comment():
    while True:
        comment_id = _solicitar_entero(
            'Ingrese ID del comentario [1-500]: '
        )

        if 1 <= comment_id <= 500:
            return comment_id

        print('El ID debe estar entre 1 y 500.')


def _solicitar_id_post():
    while True:
        post_id = _solicitar_entero(
            'Ingrese ID del post [1-100]: '
        )

        if 1 <= post_id <= 100:
            return post_id

        print('El ID del post debe estar entre 1 y 100.')


def obtener_comments():
    """Consulta todos los comentarios."""

    tabla = PrettyTable(hrules=HRuleStyle.ALL)

    tabla = get_comments(tabla)

    if len(tabla.rows) > 0:
        print(tabla)


def obtener_comment_por_id():
    """Consulta un comentario por ID."""

    comment_id = _solicitar_id_comment()

    comment = get_comment_by_id(comment_id)

    if comment is None:
        return

    tabla = PrettyTable(hrules=HRuleStyle.ALL)

    tabla.field_names = [
        'Id', 'Id Post', 'Nombre', 'Email', 'Comentario'
    ]

    tabla.add_row([
        comment['id'],
        comment['postId'],
        comment['name'],
        comment['email'],
        comment['body']
    ])

    print(tabla)


def crear_comment():
    """Solicita los datos para crear un comentario."""

    post_id = _solicitar_id_post()
    nombre = input('Nombre: ')
    email = input('Email: ')
    contenido = input('Comentario: ')

    post_comments(post_id, nombre, email, contenido)


def actualizar_comment():
    """Solicita los datos para actualizar un comentario."""

    comment_id = _solicitar_id_comment()
    post_id = _solicitar_id_post()

    nombre = input('Nuevo nombre: ')
    email = input('Nuevo email: ')
    contenido = input('Nuevo comentario: ')

    update_comment(
        comment_id,
        post_id,
        nombre,
        email,
        contenido
    )


def eliminar_comment():
    """Solicita el ID del comentario que se eliminará."""

    comment_id = _solicitar_id_comment()

    delete_comment(comment_id)