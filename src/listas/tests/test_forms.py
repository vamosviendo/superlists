from unittest import TestCase

from listas.forms import ItemForm, EMPTY_ITEM_ERROR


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
