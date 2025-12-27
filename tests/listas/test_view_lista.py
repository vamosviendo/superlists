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
    asserts.assertContains(response, f'<form method="POST" action="/listas/{milista.id}/add_item">')
    asserts.assertContains(
        response,
        '<input name="item_text" id="id_new_item" placeholder="Ingrese una tarea pendiente"',
        html=True,
    )


def test_muestra_solo_los_items_de_la_lista(client, milista, item1, item2):
    otra_lista = Lista.objects.create()
    Item.objects.create(texto="Item de otra lista", lista=otra_lista)

    response = client.get(f"/listas/{milista.id}/")

    asserts.assertContains(response, item1.texto)
    asserts.assertContains(response, item2.texto)
    asserts.assertNotContains(response, "Item de otra lista")
