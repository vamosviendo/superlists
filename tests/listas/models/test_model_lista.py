def test_get_absolute_url(milista):
    assert milista.get_absolute_url() == f"/listas/{milista.id}/"
