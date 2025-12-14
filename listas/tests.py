from django.test import TestCase


class HomePageTest(TestCase):
    def test_pagina_home_devuelve_html_correcto_2(self):
        response = self.client.get("/")
        self.assertContains(response, "<title>Lista de tareas pendientes</title>")
        self.assertContains(response, "<html>")
        self.assertContains(response, "</html>")
