from pytest_django import asserts


def test_pagina_home_devuelve_html_correcto(client):
    response = client.get("/")
    asserts.assertTemplateUsed(response, "home.html")
