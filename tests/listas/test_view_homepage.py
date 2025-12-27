import lxml.html

from pytest_django import asserts


def test_usa_template_home(client):
    response = client.get("/")
    asserts.assertTemplateUsed(response, "home.html")


def test_muestra_form_de_entrada(client):
    response = client.get("/")
    parsed = lxml.html.fromstring(response.content)
    [form] = parsed.cssselect("form[method=POST]")
    assert form.get("action") == "/listas/nueva"
    inputs = form.cssselect("input")
    assert "item_text" in [input.get("name") for input in inputs]
