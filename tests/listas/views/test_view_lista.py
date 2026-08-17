import lxml.html

from pytest_django import asserts

from listas.forms import DUPLICATE_ITEM_ERROR, EMPTY_ITEM_ERROR
from listas.models import Item, Lista


def _postear_input_invalido(client):
    milista = Lista.objects.create()
    return client.post(f"/listas/{milista.id}/", data={"texto": ""})


def test_usa_template_lista(client, milista):
    response = client.get(f"/listas/{milista.id}/")
    asserts.assertTemplateUsed(response, "lista.html")


def test_muestra_form_de_entrada(client, milista):
    response = client.get(f"/listas/{milista.id}/")
    parsed = lxml.html.fromstring(response.content)
    [form] = parsed.cssselect("form[method=POST]")
    assert form.get("action") == f"/listas/{milista.id}/"
    inputs = form.cssselect("input")
    assert "texto" in [input.get("name") for input in inputs]


def test_muestra_solo_los_items_de_la_lista(client, milista, item, item2):
    otra_lista = Lista.objects.create()
    Item.objects.create(texto="Item de otra lista", lista=otra_lista)

    response = client.get(f"/listas/{milista.id}/")

    asserts.assertContains(response, item.texto)
    asserts.assertContains(response, item2.texto)
    asserts.assertNotContains(response, "Item de otra lista")


def test_puede_guardar_un_POST_request_a_una_lista_existente(client, milista):
    lista_correcta = Lista.objects.create()
    client.post(
        f"/listas/{lista_correcta.id}/",
        data={"texto": "Un nuevo item para una lista existente"}
    )

    assert Item.objects.count() == 1
    nuevo_item = Item.objects.get()
    assert nuevo_item.texto == "Un nuevo item para una lista existente"
    assert nuevo_item.lista == lista_correcta


def test_POST_redirige_a_view_de_lista(client, milista):
    lista_correcta = Lista.objects.create()

    response = client.post(
        f"/listas/{lista_correcta.id}/",
        data={"texto": "Un nuevo item para una lista existente"}
    )

    asserts.assertRedirects(response, f"/listas/{lista_correcta.id}/")


def test_con_input_invalido_no_se_guarda_nada_en_la_bd(client):
    _postear_input_invalido(client)
    assert Item.objects.count() == 0


def test_con_input_invalido_se_muestra_template_de_lista(client):
    response = _postear_input_invalido(client)
    assert response.status_code == 200
    asserts.assertTemplateUsed(response, "lista.html")


def test_con_input_invalido_se_muestra_error_en_la_pagina(client):
    response = _postear_input_invalido(client)
    asserts.assertContains(response, EMPTY_ITEM_ERROR)


def test_con_input_invalido_se_agrega_clase_is_invalid(client):
    response = _postear_input_invalido(client)
    parsed = lxml.html.fromstring(response.content)
    [input] = parsed.cssselect("input[name=texto]")
    assert "is-invalid" in set(input.classes)


def test_errores_de_valiacion_de_item_duplicado_conducen_a_pagina_de_lista(client, milista, item):
    response = client.post(
        f"/listas/{milista.id}/",
        data={"texto": item.texto}
    )
    expected_error = DUPLICATE_ITEM_ERROR
    asserts.assertContains(response, expected_error)
    asserts.assertTemplateUsed(response, "lista.html")
    assert Item.objects.count() == 1
