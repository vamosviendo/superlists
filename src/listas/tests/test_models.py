from django.core.exceptions import ValidationError
from django.db.utils import IntegrityError

from django.test import TestCase

from listas.models import Item, Lista


class ListAndItemModelTest(TestCase):
    def test_guarda_y_recupera_items(self):
        milista = Lista()
        milista.save()

        primer_item = Item()
        primer_item.texto = "El primer item de lista de la historia"
        primer_item.lista = milista
        primer_item.save()

        segundo_item = Item()
        segundo_item.texto = "Item segundo"
        segundo_item.lista = milista
        segundo_item.save()

        lista_guardada = Lista.objects.get()
        self.assertEqual(lista_guardada, milista)

        items_guardados = Item.objects.all()
        self.assertEqual(items_guardados.count(), 2)

        primer_item_guardado = items_guardados[0]
        segundo_item_guardado = items_guardados[1]
        self.assertEqual(primer_item_guardado.texto, "El primer item de lista de la historia")
        self.assertEqual(primer_item_guardado.lista, milista)
        self.assertEqual(segundo_item_guardado.texto, "Item segundo")
        self.assertEqual(segundo_item_guardado.lista, milista)

    def test_no_puede_guardar_items_nulos(self):
        milista = Lista.objects.create()
        item = Item(lista=milista, texto=None)
        with self.assertRaises(IntegrityError):
            item.save()

    def test_no_puede_guardar_items_vacios(self):
        milista = Lista.objects.create()
        item = Item(lista=milista, texto="")
        with self.assertRaises(ValidationError):
            item.full_clean()

    def test_get_absolute_url(self):
        milista = Lista.objects.create()
        self.assertEqual(milista.get_absolute_url(), f"/listas/{milista.id}/")

    def test_items_duplicados_son_no_validos(self):
        milista = Lista.objects.create()
        Item.objects.create(lista=milista, texto="Un item")
        with self.assertRaises(ValidationError):
            item_duplicado = Item(lista=milista, texto="Un item")
            item_duplicado.full_clean()

    def test_items_duplicados_son_validos_si_son_de_otra_lista(self):
        milista = Lista.objects.create()
        otra_lista = Lista.objects.create()
        Item.objects.create(lista=milista, texto="Un item")
        item = Item(lista=otra_lista, texto="Un item")
        item.full_clean()
