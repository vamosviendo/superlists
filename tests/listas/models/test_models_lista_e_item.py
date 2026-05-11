from django.core.exceptions import ValidationError
from django.db.utils import IntegrityError

import pytest

from listas.models import Item, Lista


def test_guarda_y_recupera_items():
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
    assert lista_guardada == milista

    items_guardados = Item.objects.all()
    assert items_guardados.count() == 2

    primer_item_guardado = items_guardados[0]
    segundo_item_guardado = items_guardados[1]
    assert primer_item_guardado.texto == "El primer item de lista de la historia"
    assert primer_item_guardado.lista == milista
    assert segundo_item_guardado.texto == "Item segundo"
    assert segundo_item_guardado.lista == milista


def test_no_puede_guardar_items_nulos(milista):
    item = Item(lista=milista, texto=None)
    with pytest.raises(IntegrityError):
        item.save()


def test_no_puede_guardar_items_vacios(milista):
    item = Item(lista=milista, texto="")
    with pytest.raises(ValidationError):
        item.full_clean()


def test_get_absolute_url(milista):
    assert milista.get_absolute_url() == f"/listas/{milista.id}/"
