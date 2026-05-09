from pytest_django import asserts

from listas.models import Item, Lista


def test_puede_guardar_un_request_POST(client):
    client.post("/listas/nueva", data={"item_text": "Un nuevo item de la lista"})
    assert Item.objects.count() == 1
    new_item = Item.objects.first()
    assert new_item.texto == "Un nuevo item de la lista"


def test_redirige_despues_de_POST(client):
    response = client.post("/listas/nueva", data={"item_text": "Un nuevo item de la lista"})
    lista_nueva = Lista.objects.get()
    asserts.assertRedirects(response, f"/listas/{lista_nueva.id}/")


