from django.core.exceptions import ValidationError
from django.db.utils import IntegrityError

from django.test import TestCase

from listas.models import Item, Lista


class ItemModelTest(TestCase):
    def test_default_text(self):
        item = Item()
        self.assertEqual(item.texto, "")

    def test_item_se_relaciona_con_lista(self):
        milista = Lista.objects.create()
        item = Item()
        item.lista = milista
        item.save()
        self.assertIn(item, milista.item_set.all())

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

    def test_string_representation(self):
        item = Item(texto="Un texto")
        self.assertEqual(str(item), "Un texto")

class ListaModelTest(TestCase):
    def test_get_absolute_url(self):
        milista = Lista.objects.create()
        self.assertEqual(milista.get_absolute_url(), f"/listas/{milista.id}/")

    def test_list_items_order(self):
        milista = Lista.objects.create()
        item1 = Item.objects.create(lista=milista, texto="i1")
        item2 = Item.objects.create(lista=milista, texto="item 2")
        item3 = Item.objects.create(lista=milista, texto="3")
        self.assertEqual(
            list(milista.item_set.all()),
            [item1, item2, item3],
        )
