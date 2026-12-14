from unittest.mock import patch, Mock
from prettytable import PrettyTable

from negocio.negocio_posts import get_posts


respuesta_falsa = Mock()
respuesta_falsa.status_code = 500
respuesta_falsa.content = b"Error interno del servidor"

with patch("negocio.negocio_posts.requests.get", return_value=respuesta_falsa):
    tabla = get_posts(PrettyTable())

print("Prueba de error HTTP finalizada.")