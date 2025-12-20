import pytest
from pytest_django import asserts

from listas.models import Lista, Item


@pytest.fixture
def otra_lista():
    return Lista.objects.create()


def test_puede_guardar_un_request_POST_en_una_lista_existente(otra_lista, milista, client):
    client.post(
        f"/listas/{milista.id}/add_item",
        data={"item_text": "Un nuevo item para una lista existente"}
    )

    assert Item.objects.count() == 1
    nuevo_item = Item.objects.get()
    assert nuevo_item.texto == "Un nuevo item para una lista existente"
    assert nuevo_item.lista == milista


def test_redirige_a_vista_de_lista(otra_lista, milista, client):
    response = client.post(
        f"/listas/{milista.id}/add_item",
        data={"item_text": "Un nuevo item para una lista existente"}
    )
    asserts.assertRedirects(response, f"/listas/{milista.id}/")
