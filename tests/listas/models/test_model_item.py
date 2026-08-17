from django.core.exceptions import ValidationError
from django.db.utils import IntegrityError

import pytest

from listas.models import Item, Lista


def test_default_text(milista):
    item = Item()
    assert item.texto == ""


def test_item_se_relaciona_con_lista(milista):
    item = Item()
    item.lista = milista
    item.save()
    assert item in milista.item_set.all()


def test_no_puede_guardar_items_nulos(milista):
    item = Item(lista=milista, texto=None)
    with pytest.raises(IntegrityError):
        item.save()


def test_no_puede_guardar_items_vacios(milista):
    item = Item(lista=milista, texto="")
    with pytest.raises(ValidationError):
        item.full_clean()


def test_items_duplicados_son_no_validos(milista):
    Item.objects.create(lista=milista, texto="Un item")
    with pytest.raises(ValidationError):
        item_duplicado = Item(lista=milista, texto="Un item")
        item_duplicado.full_clean()


def test_items_duplicados_son_validos_si_son_de_otra_lista(milista):
    otra_lista = Lista.objects.create()
    Item.objects.create(lista=milista, texto="Un item")
    item = Item(lista=otra_lista, texto="Un item")
    item.full_clean()


def test_string_representation():
    item = Item(texto="Un texto")
    assert str(item) == "Un texto"
