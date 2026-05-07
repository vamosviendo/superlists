from unittest import TestCase

from selenium.webdriver import Keys
from selenium.webdriver.common.by import By


def test_puede_empezar_una_lista_de_tareas(browser):
    # Edith oyó sobre una nueva app de tareas pendientes online
    # Va a mirar su homepage
    browser.get(browser.base_url)

    # Observa que el título y el encabezado de la página mencionan listas de tareas
    assert "tareas pendientes" in browser.title
    header_text = browser.find_element(By.TAG_NAME, "h1").text
    assert "tareas pendientes" in header_text

    # Se la invita a cargar una tarea inmediatamente
    inputbox = browser.find_element(By.ID, "id_new_item")
    assert inputbox.get_attribute("placeholder") == "Ingrese una tarea pendiente"

    # Tipea "Comprar plumas de pavo real" en una caja de texto
    inputbox.send_keys("Comprar plumas de pavo real")

    # Cuando pulsa enter, la página se actualiza y ahora muestra
    # "1: Comprar plumas de pavo real" como item de una lista de tareas
    inputbox.send_keys(Keys.ENTER)
    browser.esperar_fila_en_tabla_de_lista("1. Comprar plumas de pavo real")

    # Todavía hay una caja de texto invitándola a agregar otro item.
    # Ingresa "Usar plumas de pavo real para hacer una mosca"
    inputbox = browser.find_element(By.ID, "id_new_item")
    inputbox.send_keys("Usar plumas de pavo real para hacer una mosca")
    inputbox.send_keys(Keys.ENTER)

    # La página vuelva a actualizarse, y ahora muestra ambos items en su lista
    browser.esperar_fila_en_tabla_de_lista("2. Usar plumas de pavo real para hacer una mosca")
    browser.esperar_fila_en_tabla_de_lista("1. Comprar plumas de pavo real")

    # Satisfecha, se vuelve a la cama.


def test_varios_usuarios_pueden_iniciar_listas_en_urls_distintas(browser):
    tc = TestCase()
    # Edith comienza una nueva lista de tareas pendientes
    browser.get(browser.base_url)
    inputbox = browser.find_element(By.ID, "id_new_item")
    inputbox.send_keys("Comprar plumas de pavo real")
    inputbox.send_keys(Keys.ENTER)
    browser.esperar_fila_en_tabla_de_lista("1. Comprar plumas de pavo real")

    # Puede ver que su lista tiene una URL única
    edith_list_url = browser.current_url
    tc.assertRegex(edith_list_url, "/listas/.+")

    # Ahora un nuevo usuario, Francis, llega al sitio

    ## Eliminamos todas las cookies del browser
    ## como forma de simular una sesión de usuario totalmente nueva
    browser.delete_all_cookies()

    # Francis visita la página home. No hay señales de la lista de Edith
    browser.get(browser.base_url)
    page_text = browser.find_element(By.TAG_NAME, "body").text
    assert "Comprar plumas de pavo real" not in page_text

    # Francis inicia una nueva lista ingresando un nuevo item.
    # Es menos interesante que Edith
    inputbox = browser.find_element(By.ID, "id_new_item")
    inputbox.send_keys("Comprar leche")
    inputbox.send_keys(Keys.ENTER)
    browser.esperar_fila_en_tabla_de_lista("1. Comprar leche")

    # Francis tiene su propia url única
    francis_list_url = browser.current_url
    tc.assertRegex(francis_list_url, "/listas/.+")
    assert francis_list_url != edith_list_url

    # Una vez más, no hay huellas de la lista de Edith
    page_text = browser.find_element(By.TAG_NAME, "body").text

    assert "Comprar plumas de pavo real" not in page_text
    assert "Comprar leche" in page_text

    # Satisfechos ambos vuelven a dormir
