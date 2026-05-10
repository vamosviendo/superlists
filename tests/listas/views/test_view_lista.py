import lxml.html

import pytest
from pytest_django import asserts

from listas.models import Item, Lista


@pytest.fixture
def item1(milista):
    return Item.objects.create(texto="Item 1", lista=milista)


@pytest.fixture
def item2(milista):
    return Item.objects.create(texto="Item 2", lista=milista)


def test_usa_template_lista(client, milista):
    response = client.get(f"/listas/{milista.id}/")
    asserts.assertTemplateUsed(response, "lista.html")


def test_muestra_form_de_entrada(client, milista):
    response = client.get(f"/listas/{milista.id}/")
    parsed = lxml.html.fromstring(response.content)
    [form] = parsed.cssselect("form[method=POST]")
    assert form.get("action") == f"/listas/{milista.id}/"
    inputs = form.cssselect("input")
    assert "item_text" in [input.get("name") for input in inputs]


def test_muestra_solo_los_items_de_la_lista(client, milista, item1, item2):
    otra_lista = Lista.objects.create()
    Item.objects.create(texto="Item de otra lista", lista=otra_lista)

    response = client.get(f"/listas/{milista.id}/")

    asserts.assertContains(response, item1.texto)
    asserts.assertContains(response, item2.texto)
    asserts.assertNotContains(response, "Item de otra lista")


def test_puede_guardar_un_POST_request_a_una_lista_existente(client, milista):
    lista_correcta = Lista.objects.create()
    client.post(
        f"/listas/{lista_correcta.id}/",
        data={"item_text": "Un nuevo item para una lista existente"}
    )

    assert Item.objects.count() == 1
    nuevo_item = Item.objects.get()
    assert nuevo_item.texto == "Un nuevo item para una lista existente"
    assert nuevo_item.lista == lista_correcta


def test_POST_redirige_a_view_de_lista(client, milista):
    lista_correcta = Lista.objects.create()

    response = client.post(
        f"/listas/{lista_correcta.id}/",
        data={"item_text": "Un nuevo item para una lista existente"}
    )

    asserts.assertRedirects(response, f"/listas/{lista_correcta.id}/")


def test_errores_de_validacion_llegan_a_pagina_de_lista(client, milista):
    response = client.post(
        f"/listas/{milista.id}/",
        data={"item_text": ""},
    )
    assert response.status_code == 200
    asserts.assertTemplateUsed(response, "lista.html")
    expected_error = "No se admiten items vacíos en la lista"
    asserts.assertContains(response, expected_error)
