def test_get_absolute_url(milista):
    assert milista.get_absolute_url() == f"/listas/{milista.id}/"


def test_list_items_order(milista):
    item1 = milista.item_set.create(texto="i1")
    item2 = milista.item_set.create(texto="item 2")
    item3 = milista.item_set.create(texto="3")
    assert list(milista.item_set.all()) == [item1, item2, item3]
