
"""Interfaz de usuario para las operaciones de users."""

from prettytable import PrettyTable, HRuleStyle

from negocio.negocio_users import (
    get_users,
    get_user_by_id,
    post_users,
    update_user,
    delete_user
)


def _solicitar_entero(mensaje):
    """Solicita un número entero válido."""

    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print('Ingrese un número entero válido.')


def _solicitar_id_usuario():
    """Solicita un ID de usuario entre 1 y 10."""

    while True:
        user_id = _solicitar_entero(
            'Ingrese ID de usuario [1-10]: '
        )

        if 1 <= user_id <= 10:
            return user_id

        print('El ID de usuario debe estar entre 1 y 10.')


def obtener_users():
    """Consulta todos los usuarios."""

    tabla = PrettyTable(hrules=HRuleStyle.ALL)

    tabla = get_users(tabla)

    if len(tabla.rows) > 0:
        print(tabla)


def obtener_user_por_id():
    """Consulta un usuario por ID."""

    user_id = _solicitar_id_usuario()

    usuario = get_user_by_id(user_id)

    if usuario is None:
        return

    direccion = usuario['address']
    empresa = usuario['company']

    tabla = PrettyTable(hrules=HRuleStyle.ALL)

    tabla.field_names = [
        'Id', 'Nombre', 'Usuario', 'Email',
        'Dirección', 'Teléfono', 'Sitio web', 'Empresa'
    ]

    tabla.add_row([
        usuario['id'],
        usuario['name'],
        usuario['username'],
        usuario['email'],
        f"{direccion['street']}, {direccion['suite']}, "
        f"{direccion['city']}, {direccion['zipcode']}",
        usuario['phone'],
        usuario['website'],
        empresa['name']
    ])

    print(tabla)


def _solicitar_direccion():
    """Solicita los datos de dirección del usuario."""

    print('\n--- Dirección ---')

    street = input('Calle: ')
    suite = input('Suite: ')
    city = input('Ciudad: ')
    zipcode = input('Código postal: ')

    print('\n--- Coordenadas ---')

    lat = input('Latitud: ')
    lng = input('Longitud: ')

    return {
        'street': street,
        'suite': suite,
        'city': city,
        'zipcode': zipcode,
        'geo': {
            'lat': lat,
            'lng': lng
        }
    }


def _solicitar_empresa():
    """Solicita los datos de la empresa del usuario."""

    print('\n--- Empresa ---')

    name = input('Nombre de la empresa: ')
    catch_phrase = input('Frase comercial: ')
    bs = input('Actividad de la empresa: ')

    return {
        'name': name,
        'catchPhrase': catch_phrase,
        'bs': bs
    }


def crear_user():
    """Solicita los datos para crear un usuario."""

    nombre = input('Nombre completo: ')
    username = input('Nombre de usuario: ')
    email = input('Correo electrónico: ')

    direccion = _solicitar_direccion()

    phone = input('Teléfono: ')
    website = input('Sitio web: ')

    empresa = _solicitar_empresa()

    post_users(
        nombre,
        username,
        email,
        direccion,
        phone,
        website,
        empresa
    )


def actualizar_user():
    """Solicita los datos para actualizar un usuario."""

    user_id = _solicitar_id_usuario()

    nombre = input('Nuevo nombre completo: ')
    username = input('Nuevo nombre de usuario: ')
    email = input('Nuevo correo electrónico: ')

    direccion = _solicitar_direccion()

    phone = input('Nuevo teléfono: ')
    website = input('Nuevo sitio web: ')

    empresa = _solicitar_empresa()

    update_user(
        user_id,
        nombre,
        username,
        email,
        direccion,
        phone,
        website,
        empresa
    )


def eliminar_user():
    """Solicita el ID del usuario que se eliminará."""

    user_id = _solicitar_id_usuario()

    delete_user(user_id)
