import pytest
from pytest_django import asserts

from listas.models import Item, Lista


@pytest.fixture
def url():
    return "/listas/la-unica-lista-del-mundo/"


@pytest.fixture
def milista():
    return Lista.objects.create()


@pytest.fixture
def item1(milista):
    return Item.objects.create(texto="Item 1", lista=milista)


@pytest.fixture
def item2(milista):
    return Item.objects.create(texto="Item 2", lista=milista)


def test_usa_template_lista(client, url):
    response = client.get(url)
    asserts.assertTemplateUsed(response, "lista.html")


def test_muestra_form_de_entrada(client, url):
    response = client.get(url)
    asserts.assertContains(response, '<form method="POST" action="/listas/nueva">')
    asserts.assertContains(response, '<input name="item_text"')


def test_muestra_todos_los_items_de_la_lista(client, url, item1, item2):
    response = client.get(url)
    asserts.assertContains(response, item1.texto)
    asserts.assertContains(response, item2.texto)
