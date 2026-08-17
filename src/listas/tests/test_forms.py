from django.test import TestCase

from listas.forms import (
    DUPLICATE_ITEM_ERROR,
    EMPTY_ITEM_ERROR,
    ExistingListItemForm,
    ItemForm
)
from listas.models import Item, Lista


class ItemFormTest(TestCase):
    def test_form_item_input_has_placeholder_and_css_classes(self):
        form = ItemForm()

        rendered = form.as_p()

        self.assertIn('placeholder="Ingrese una tarea"', rendered)
        self.assertIn('class="form-control form-control-lg"', rendered)

    def test_form_validation_for_blank_items(self):
        form = ItemForm(data={"texto": ""})
        self.assertFalse(form.is_valid())
        self.assertEqual(form.errors["texto"], [EMPTY_ITEM_ERROR])

    def test_invalid_form_has_bootstrap_is_invalid_css_class(self):
        form = ItemForm(data={"texto": ""})
        self.assertFalse(form.is_valid())
        field = form.fields["texto"]
        self.assertEqual(
            field.widget.attrs["class"],
            "form-control form-control-lg is-invalid",
        )

    def test_form_save_handles_saving_to_a_list(self):
        milista = Lista.objects.create()
        form = ItemForm(data={"texto": "hacerme"})
        new_item = form.save(lista=milista)
        self.assertEqual(new_item, Item.objects.get())
        self.assertEqual(new_item.texto, "hacerme")
        self.assertEqual(new_item.lista, milista)


class ExistingListItemFormTest(TestCase):
    def test_form_renders_item_text_input(self):
        milista = Lista.objects.create()
        form = ExistingListItemForm(lista=milista)
        self.assertIn('placeholder="Ingrese una tarea"', form.as_p())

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
