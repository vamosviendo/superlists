from listas.forms import ItemForm, EMPTY_ITEM_ERROR
from listas.models import Item


def test_form_item_input_has_placeholder_and_css_classes():
    form = ItemForm()

    rendered = form.as_p()

    assert 'placeholder="Ingrese una tarea"' in rendered
    assert 'class="form-control form-control-lg"' in rendered


def test_form_validation_for_blank_items():
    form = ItemForm(data={"texto": ""})
    assert not form.is_valid()
    assert form.errors["texto"] == [EMPTY_ITEM_ERROR]


def test_invalid_form_has_bootstrap_is_invalid_css_class():
    form = ItemForm(data={"texto": ""})
    assert not form.is_valid()
    field = form.fields["texto"]
    assert field.widget.attrs["class"] == "form-control form-control-lg is-invalid"



def test_form_save_handles_saving_to_a_list(milista):
    form = ItemForm(data={"texto": "hacerme"})
    new_item = form.save(lista=milista)
    assert new_item == Item.objects.get()
    assert new_item.texto == "hacerme"
    assert new_item.lista == milista
