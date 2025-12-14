from django.test import TestCase
from django.http import HttpRequest

from listas.views import home_page


class HomePageTest(TestCase):
    def test_pagina_home_devuelve_html_correcto(self):
        request = HttpRequest()
        response = home_page(request)
        html = response.content.decode("utf8")
        self.assertIn("<title>Lista de tareas pendientes</title>", html)
        self.assertTrue(html.startswith("<html>"))
        self.assertTrue(html.endswith("</html>"))
