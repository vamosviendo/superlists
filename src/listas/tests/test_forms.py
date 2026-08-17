from django.test import TestCase

from listas.forms import (
    DUPLICATE_ITEM_ERROR,
    EMPTY_ITEM_ERROR,
    ExistingListItemForm,
    ItemForm
)
from listas.models import Item, Lista


class ItemFormTest(TestCase):
    def test_form_validation_for_blank_items(self):
        form = ItemForm(data={"texto": ""})
        self.assertFalse(form.is_valid())
        self.assertEqual(form.errors["texto"], [EMPTY_ITEM_ERROR])

    def test_form_save_handles_saving_to_a_list(self):
        milista = Lista.objects.create()
        form = ItemForm(data={"texto": "hacerme"})
        new_item = form.save(lista=milista)
        self.assertEqual(new_item, Item.objects.get())
        self.assertEqual(new_item.texto, "hacerme")
        self.assertEqual(new_item.lista, milista)


class ExistingListItemFormTest(TestCase):
    def test_form_validation_for_blank_items(self):
        milista = Lista.objects.create()
        form = ExistingListItemForm(lista=milista, data={"texto": ""})
        self.assertFalse(form.is_valid())
        self.assertEqual(form.errors["texto"], [EMPTY_ITEM_ERROR])

    def test_form_validation_for_duplicate_items(self):
        milista = Lista.objects.create()
        Item.objects.create(lista=milista, texto="Un item")
        form = ExistingListItemForm(lista=milista, data={"texto": "Un item"})
        self.assertFalse(form.is_valid())
        self.assertEqual(form.errors["texto"], [DUPLICATE_ITEM_ERROR])

    def test_form_save(self):
        milista = Lista.objects.create()
        form = ExistingListItemForm(lista=milista, data={"texto": "Un item"})
        self.assertTrue(form.is_valid())
        nuevo_item = form.save()
        self.assertEqual(nuevo_item, Item.objects.get())
