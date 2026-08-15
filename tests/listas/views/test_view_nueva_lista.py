from pytest_django import asserts

from listas.forms import EMPTY_ITEM_ERROR
from listas.models import Item, Lista


def _postear_input_invalido(client):
    return client.post("/listas/nueva", data={"texto": ""})


def test_puede_guardar_un_request_POST(client):
    client.post("/listas/nueva", data={"texto": "Un nuevo item de la lista"})
    assert Item.objects.count() == 1
    new_item = Item.objects.first()
    assert new_item.texto == "Un nuevo item de la lista"


def test_redirige_despues_de_POST(client):
    response = client.post("/listas/nueva", data={"texto": "Un nuevo item de la lista"})
    lista_nueva = Lista.objects.get()
    asserts.assertRedirects(response, f"/listas/{lista_nueva.id}/")


def test_con_input_invalido_no_se_guarda_nada_en_la_bd(client):
    _postear_input_invalido(client)
    assert Lista.objects.count() == 0
    assert Item.objects.count() == 0


def test_con_input_invalido_se_muestra_template_de_lista(client):
    response = _postear_input_invalido(client)
    assert response.status_code == 200
    asserts.assertTemplateUsed(response, "home.html")


def test_con_input_invalido_se_muestra_error_en_la_pagina(client):
    response = _postear_input_invalido(client)
    asserts.assertContains(response, EMPTY_ITEM_ERROR)
