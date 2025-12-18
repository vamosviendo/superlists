from django.test import TestCase

from listas.models import Item


class HomePageTest(TestCase):
    def test_usa_template_home(self):
        response = self.client.get("/")
        self.assertTemplateUsed(response, "home.html")

    def test_muestra_form_de_entrada(self):
        response = self.client.get("/")
        self.assertContains(response, '<form method="POST" action="/">')
        self.assertContains(response, '<input name="item_text"')

    def test_puede_guardar_un_request_POST(self):
        self.client.post("/", data={"item_text": "Un nuevo item de la lista"})

        self.assertEqual(Item.objects.count(), 1)
        new_item = Item.objects.first()
        self.assertEqual(new_item.texto, "Un nuevo item de la lista")

    def test_redirige_despues_de_POST(self):
        response = self.client.post("/", data={"item_text": "Un nuevo item de la lista"})
        self.assertRedirects(response, "/listas/la-unica-lista-del-mundo/")

    def test_solo_salva_items_cuando_es_necesario(self):
        self.client.get("/")
        self.assertEqual(Item.objects.count(), 0)


class ListViewTest(TestCase):
    def test_usa_template_lista(self):
        response = self.client.get("/listas/la-unica-lista-del-mundo/")
        self.assertTemplateUsed(response, "lista.html")

    def test_muestra_form_de_entrada(self):
        response = self.client.get("/listas/la-unica-lista-del-mundo/")
        self.assertContains(response, '<form method="POST" action="/">')
        self.assertContains(response, '<input name="item_text"')

    def test_muestra_todos_los_items_de_la_lista(self):
        Item.objects.create(texto="item 1")
        Item.objects.create(texto="item 2")

        response = self.client.get("/listas/la-unica-lista-del-mundo/")

        self.assertContains(response, "item 1")
        self.assertContains(response, "item 2")


class ItemModelTest(TestCase):
    def test_guarda_y_recupera_items(self):
        primer_item = Item()
        primer_item.texto = "El primer item de lista de la historia"
        primer_item.save()

        segundo_item = Item()
        segundo_item.texto = "Item segundo"
        segundo_item.save()

        items_guardados = Item.objects.all()
        self.assertEqual(items_guardados.count(), 2)

        primer_item_guardado = items_guardados[0]
        segundo_item_guardado = items_guardados[1]
        self.assertEqual(primer_item_guardado.texto, "El primer item de lista de la historia")
        self.assertEqual(segundo_item_guardado.texto, "Item segundo")
