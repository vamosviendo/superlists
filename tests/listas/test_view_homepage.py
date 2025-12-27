from pytest_django import asserts


def test_usa_template_home(client):
    response = client.get("/")
    asserts.assertTemplateUsed(response, "home.html")


def test_muestra_form_de_entrada(client):
    response = client.get("/")
    asserts.assertContains(response, '<form method="POST" action="/listas/nueva">')
    asserts.assertContains(
        response,
        '<input name="item_text" id="id_new_item" placeholder="Ingrese una tarea pendiente"',
        html=True,
    )
