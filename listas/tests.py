from django.test import TestCase


class HomePageTest(TestCase):
    def test_pagina_home_devuelve_html_correcto_2(self):
        response = self.client.get("/")
        self.assertTemplateUsed(response, "home.html")

    def test_muestra_form_de_entrada(self):
        response = self.client.get("/")
        self.assertContains(response, '<form method="POST">')
        self.assertContains(response, '<input name="item_text"')

    def test_puede_guardar_un_request_POST(self):
        response = self.client.post("/", data={"item_text": "Un nuevo item de la lista"})
        self.assertContains(response, "Un nuevo item de la lista")
        self.assertTemplateUsed(response, "home.html")
