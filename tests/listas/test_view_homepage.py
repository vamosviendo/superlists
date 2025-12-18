import pytest
from pytest_django import asserts

from listas.models import Item


def test_usa_template_home(client):
    response = client.get("/")
    asserts.assertTemplateUsed(response, "home.html")


def test_muestra_form_de_entrada(client):
    response = client.get("/")
    asserts.assertContains(response, '<form method="POST" action="/">')
    asserts.assertContains(response, '<input name="item_text"')


def test_puede_guardar_un_request_POST(client):
    client.post("/", data={"item_text": "Un nuevo item de la lista"})
    assert Item.objects.count() == 1
    new_item = Item.objects.first()
    assert new_item.texto == "Un nuevo item de la lista"


def test_redirige_despues_de_POST(client):
    response = client.post("/", data={"item_text": "Un nuevo item de la lista"})
    asserts.assertRedirects(response, "/listas/la-unica-lista-del-mundo/")


def test_solo_salva_items_cuando_es_necesario(client):
    client.get("/")
    assert Item.objects.count() == 0
