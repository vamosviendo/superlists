import html

import lxml.html

from django.test import TestCase

from listas.forms import DUPLICATE_ITEM_ERROR, EMPTY_ITEM_ERROR
from listas.models import Item, Lista


class HomePageTest(TestCase):
    def test_usa_template_home(self):
        response = self.client.get("/")
        self.assertTemplateUsed(response, "home.html")

    def test_muestra_form_de_entrada(self):
        response = self.client.get("/")
        parsed = lxml.html.fromstring(response.content)
        [form] = parsed.cssselect("form[method=POST]")
        self.assertEqual(form.get("action"), "/listas/nueva")
        inputs = form.cssselect("input")
        self.assertIn("texto", [input.get("name") for input in inputs])


class NewListViewTest(TestCase):
    def postear_input_invalido(self):
        return self.client.post("/listas/nueva", data={"texto": ""})

    def test_puede_guardar_un_request_POST(self):
        self.client.post("/listas/nueva", data={"texto": "Un nuevo item de la lista"})

        self.assertEqual(Item.objects.count(), 1)
        new_item = Item.objects.get()
        self.assertEqual(new_item.texto, "Un nuevo item de la lista")

    def test_redirige_despues_de_POST(self):
        response = self.client.post("/listas/nueva", data={"texto": "Un nuevo item de la lista"})
        lista_nueva = Lista.objects.get()
        self.assertRedirects(response, f"/listas/{lista_nueva.id}/")

    def test_con_input_invalido_no_se_guarda_nada_en_la_bd(self):
        self.postear_input_invalido()
        self.assertEqual(Item.objects.count(), 0)

    def test_con_input_invalido_se_muestra_template_de_lista(self):
        response = self.postear_input_invalido()
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "home.html")

    def test_con_input_invalido_se_muestra_error_en_la_pagina(self):
        response = self.postear_input_invalido()
        self.assertContains(response, html.escape(EMPTY_ITEM_ERROR))


class ListViewTest(TestCase):
    def post_invalid_input(self):
        milista = Lista.objects.create()
        return self.client.post(f"/listas/{milista.id}/", data={"texto": ""})

    def test_usa_template_lista(self):
        milista = Lista.objects.create()
        response = self.client.get(f"/listas/{milista.id}/")
        self.assertTemplateUsed(response, "lista.html")

    def test_muestra_form_de_entrada(self):
        milista = Lista.objects.create()
        response = self.client.get(f"/listas/{milista.id}/")
        parsed = lxml.html.fromstring(response.content)
        [form] = parsed.cssselect("form[method=POST]")
        self.assertEqual(form.get("action"), f"/listas/{milista.id}/")
        inputs = form.cssselect("input")
        self.assertIn("texto", [input.get("name") for input in inputs])

    def test_muestra_solo_los_items_de_la_lista(self):
        lista_correcta = Lista.objects.create()
        Item.objects.create(texto="item 1", lista=lista_correcta)
        Item.objects.create(texto="item 2", lista=lista_correcta)
        otra_lista = Lista.objects.create()
        Item.objects.create(texto="Item de otra lista", lista=otra_lista)

        response = self.client.get(f"/listas/{lista_correcta.id}/")

        self.assertContains(response, "item 1")
        self.assertContains(response, "item 2")
        self.assertNotContains(response, "Item de otra lista")

    def test_puede_guardar_un_POST_request_a_una_lista_existente(self):
        otra_lista = Lista.objects.create()
        lista_correcta = Lista.objects.create()

        self.client.post(
            f"/listas/{lista_correcta.id}/",
            data={"texto": "Un nuevo item para una lista existente"},
        )

        self.assertEqual(Item.objects.count(), 1)
        nuevo_item = Item.objects.get()
        self.assertEqual(nuevo_item.texto, "Un nuevo item para una lista existente")
        self.assertEqual(nuevo_item.lista, lista_correcta)

    def test_POST_redirige_a_view_de_lista(self):
        otra_lista = Lista.objects.create()
        lista_correcta = Lista.objects.create()

        response = self.client.post(
            f"/listas/{lista_correcta.id}/",
            data={"texto": "Un nuevo item para una lista existente"},
        )

        self.assertRedirects(response, f"/listas/{lista_correcta.id}/")

    def test_con_input_invalido_no_se_guarda_nada_en_la_bd(self):
        self.post_invalid_input()
        self.assertEqual(Item.objects.count(), 0)

    def test_con_input_invalido_se_muestra_template_de_lista(self):
        response = self.post_invalid_input()
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "lista.html")

    def test_con_input_invalido_se_muestra_error_en_la_pagina(self):
        response = self.post_invalid_input()
        self.assertContains(response, html.escape(EMPTY_ITEM_ERROR))

    def test_con_input_invalido_se_agrega_clase_is_invalid(self):
        response = self.post_invalid_input()
        parsed = lxml.html.fromstring(response.content)
        [input] = parsed.cssselect("input[name=texto]")
        self.assertIn("is-invalid", set(input.classes))

    def test_errores_de_validacion_de_item_duplicado_conducen_a_pagina_de_listas(self):
        milista = Lista.objects.create()
        Item.objects.create(lista=milista, texto="Un item")

        response = self.client.post(
            f"/listas/{milista.id}/",
            data={"texto": "Un item"}
        )

        expected_error = html.escape(DUPLICATE_ITEM_ERROR)
        self.assertContains(response, expected_error)
        self.assertTemplateUsed(response, "lista.html")
        self.assertEqual(Item.objects.count(), 1)
