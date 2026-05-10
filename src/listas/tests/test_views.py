import lxml.html

from django.test import TestCase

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
        self.assertIn("item_text", [input.get("name") for input in inputs])


class NewListViewTest(TestCase):
    def test_puede_guardar_un_request_POST(self):
        self.client.post("/listas/nueva", data={"item_text": "Un nuevo item de la lista"})

        self.assertEqual(Item.objects.count(), 1)
        new_item = Item.objects.get()
        self.assertEqual(new_item.texto, "Un nuevo item de la lista")

    def test_redirige_despues_de_POST(self):
        response = self.client.post("/listas/nueva", data={"item_text": "Un nuevo item de la lista"})
        lista_nueva = Lista.objects.get()
        self.assertRedirects(response, f"/listas/{lista_nueva.id}/")

    def test_errores_de_validacion_son_devueltos_a_template_home(self):
        response = self.client.post("/listas/nueva", data={"item_text": ""})
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "home.html")
        expected_error = "No se admiten items vacíos en la lista"
        self.assertContains(response, expected_error)

    def test_items_invalidos_no_se_guardan(self):
        self.client.post("/listas/nueva", data={"item_text": ""})
        self.assertEqual(Lista.objects.count(), 0)
        self.assertEqual(Item.objects.count(), 0)


class NewItemViewTest(TestCase):
    def test_puede_guardar_un_request_POST_en_una_lista_existente(self):
        otra_lista = Lista.objects.create()
        lista_correcta = Lista.objects.create()

        self.client.post(
            f"/listas/{lista_correcta.id}/add_item",
            data={"item_text": "Un nuevo item para una lista existente"},
        )

        self.assertEqual(Item.objects.count(), 1)
        nuevo_item = Item.objects.get()
        self.assertEqual(nuevo_item.texto, "Un nuevo item para una lista existente")
        self.assertEqual(nuevo_item.lista, lista_correcta)

    def test_redirige_a_vista_de_lista(self):
        otra_lista = Lista.objects.create()
        lista_correcta = Lista.objects.create()

        response = self.client.post(
            f"/listas/{lista_correcta.id}/add_item",
            data={"item_text": "Un nuevo item para una lista existente"},
        )

        self.assertRedirects(response, f"/listas/{lista_correcta.id}/")


class ListViewTest(TestCase):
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
        self.assertIn("item_text", [input.get("name") for input in inputs])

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
            data={"item_text": "Un nuevo item para una lista existente"},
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
            data={"item_text": "Un nuevo item para una lista existente"},
        )

        self.assertRedirects(response, f"/listas/{lista_correcta.id}")

    def test_errores_de_validacion_llegan_a_pagina_de_listas(self):
        lista_ = Lista.objects.create()
        response = self.client.post(
            f"/listas/{lista_.id}/",
            data={"item_text": ""},
        )
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "lista.html")
        expected_error = "No se admiten items vacíos en la lista"
        self.assertContains(response, expected_error)
