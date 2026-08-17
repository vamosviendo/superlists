import pytest

from listas.models import Item, Lista


@pytest.fixture
def milista():
    return Lista.objects.create()


@pytest.fixture
def item(milista):
    return Item.objects.create(texto="Item 1", lista=milista)


@pytest.fixture
def item2(milista):
    return Item.objects.create(texto="Item 2", lista=milista)
