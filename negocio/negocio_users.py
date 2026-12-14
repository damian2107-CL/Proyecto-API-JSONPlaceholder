
"""Operaciones de negocio para users de JSONPlaceholder."""

import requests
from prettytable import PrettyTable

from auxiliares.urls import users_url


def _respuesta_exitosa(respuesta):
    return 200 <= respuesta.status_code < 300


def get_users(tabla: PrettyTable):
    """Obtiene todos los usuarios."""

    try:
        respuesta = requests.get(users_url, timeout=10)

        if _respuesta_exitosa(respuesta) and respuesta.content:

            tabla.field_names = [
                'Id', 'Nombre', 'Usuario', 'Email',
                'Dirección', 'Teléfono', 'Sitio web', 'Empresa'
            ]

            tabla.max_width = {
                'Id': 5,
                'Nombre': 20,
                'Usuario': 15,
                'Email': 25,
                'Dirección': 30,
                'Teléfono': 20,
                'Sitio web': 20,
                'Empresa': 20
            }

            for usuario in respuesta.json():
                direccion = usuario['address']
                empresa = usuario['company']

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

        elif _respuesta_exitosa(respuesta):
            print('La API no devolvió usuarios.')

        else:
            print('No se pudieron obtener los usuarios.')

    except requests.RequestException as error:
        print(f'Error de conexión: {error}')

    return tabla


def get_user_by_id(user_id):
    """Obtiene un usuario por ID."""

    try:
        respuesta = requests.get(
            f'{users_url}/{user_id}',
            timeout=10
        )

        if _respuesta_exitosa(respuesta) and respuesta.content:
            return respuesta.json()

        print('No se pudo obtener el usuario.')

    except requests.RequestException as error:
        print(f'Error de conexión: {error}')

    return None


def post_users(name, username, email, address, phone, website, company):
    """Crea un usuario."""

    usuario = {
        'name': name,
        'username': username,
        'email': email,
        'address': address,
        'phone': phone,
        'website': website,
        'company': company
    }

    try:
        respuesta = requests.post(
            users_url,
            json=usuario,
            timeout=10
        )

        if _respuesta_exitosa(respuesta):
            print('Usuario creado con éxito.')

            if respuesta.content:
                print(respuesta.json())

        else:
            print('No se pudo crear el usuario.')

    except requests.RequestException as error:
        print(f'Error de conexión: {error}')


def update_user(
    user_id, name, username, email, address, phone, website, company
):
    """Actualiza un usuario."""

    usuario = {
        'name': name,
        'username': username,
        'email': email,
        'address': address,
        'phone': phone,
        'website': website,
        'company': company
    }

    try:
        respuesta = requests.put(
            f'{users_url}/{user_id}',
            json=usuario,
            timeout=10
        )

        if _respuesta_exitosa(respuesta):
            print('Usuario actualizado con éxito.')

            if respuesta.content:
                print(respuesta.json())

        else:
            print('No se pudo actualizar el usuario.')

    except requests.RequestException as error:
        print(f'Error de conexión: {error}')


def delete_user(user_id):
    """Elimina un usuario."""

    try:
        respuesta = requests.delete(
            f'{users_url}/{user_id}',
            timeout=10
        )

        if _respuesta_exitosa(respuesta):
            print(f'Usuario {user_id} eliminado con éxito.')

        else:
            print('No se pudo eliminar el usuario.')

    except requests.RequestException as error:
        print(f'Error de conexión: {error}')
