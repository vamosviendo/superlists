import pytest

from listas.models import Lista


@pytest.fixture
def milista():
    return Lista.objects.create()
