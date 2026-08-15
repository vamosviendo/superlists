from selenium.webdriver import Keys
from selenium.webdriver.common.by import By


def test_no_pueden_agregarse_items_vacios_a_la_lista(browser):
    # Edith goes to the home page and accidentally tries to submit
    # an empty list item. She hits Enter on the empty input box
    browser.get(browser.base_url)
    browser.get_item_input_box().send_keys(Keys.ENTER)

    # The browser intercepts the request, and does not load the list page
    browser.wait_for(
        lambda: browser.find_element(By.CSS_SELECTOR, "#id_texto:invalid")
    )

    # She tries again with some text for the item and the error disappears
    browser.get_item_input_box().send_keys("Comprar leche")
    browser.wait_for(
        lambda: browser.find_element(By.CSS_SELECTOR, "#id_texto:valid")
    )
    # And she can submit it successfully
    browser.get_item_input_box().send_keys(Keys.ENTER)
    browser.esperar_fila_en_tabla_de_lista("1. Comprar leche")

    # Perversely, she now decides to submit a second blank list item
    browser.get_item_input_box().send_keys(Keys.ENTER)

    # Again, the browser will not comply
    browser.esperar_fila_en_tabla_de_lista("1. Comprar leche")
    browser.wait_for(
        lambda: browser.find_element(By.CSS_SELECTOR, "#id_texto:invalid")
    )

    # And she can correct it by filling some text in
    browser.get_item_input_box().send_keys("Hacer té")
    browser.wait_for(
        lambda: browser.find_element(By.CSS_SELECTOR, "#id_texto:valid")
    )
    browser.get_item_input_box().send_keys(Keys.ENTER)
    browser.esperar_fila_en_tabla_de_lista("2. Hacer té")
