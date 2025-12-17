from listas.models import Item


def test_guarda_y_recupera_items():
    primer_item = Item()
    primer_item.texto = "El primer item de lista de la historia"
    primer_item.save()

    segundo_item = Item()
    segundo_item.texto = "Item segundo"
    segundo_item.save()

    items_guardados = Item.objects.all()
    assert items_guardados.count() == 2

    primer_item_guardado = items_guardados[0]
    segundo_item_guardado = items_guardados[1]
    assert primer_item_guardado.texto == "El primer item de lista de la historia"
    assert segundo_item_guardado.texto == "Item segundo"
