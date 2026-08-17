from listas.forms import (
    DUPLICATE_ITEM_ERROR,
    EMPTY_ITEM_ERROR,
    ExistingListItemForm
)


def test_form_renders_item_text_input(milista):
    form = ExistingListItemForm(lista=milista)
    assert 'placeholder="Ingrese una tarea"' in form.as_p()


def test_form_validation_for_blank_items(milista):
    form = ExistingListItemForm(lista=milista, data={"texto": ""})
    assert not form.is_valid()
    assert form.errors["texto"] == [EMPTY_ITEM_ERROR]


def test_form_validation_for_duplicate_items(milista, item):
    form = ExistingListItemForm(lista=milista, data={"texto": item.texto})
    assert not form.is_valid()
    assert form.errors["texto"] == [DUPLICATE_ITEM_ERROR]
