from django.test import TestCase


class HomePageTest(TestCase):
    def test_pagina_home_devuelve_html_correcto_2(self):
        response = self.client.get("/")
        self.assertTemplateUsed(response, "home.html")

    def test_muestra_contenido_de_pagina_home(self):
        response = self.client.get("/")
        self.assertContains(response, "tareas pendientes")
