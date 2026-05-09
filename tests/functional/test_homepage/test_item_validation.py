from selenium.webdriver import Keys
from selenium.webdriver.common.by import By


def test_no_pueden_agregarse_items_vacios_a_la_lista(browser):
    # Edith goes to the home page and accidentally tries to submit
    # an empty list item. She hits Enter on the empty input box
    browser.get(browser.base_url)
    browser.find_element(By.ID, "id_new_item").send_keys(Keys.ENTER)

    # The home page refreshes, and there is an error message saying
    # that list items cannot be blank
    msg = browser.wait_for(
        lambda: browser.find_element(By.CSS_SELECTOR, ".invalid-feedback")
    )
    assert msg.text == "No se admiten items vacíos en la lista"

    # She tries again with some text for the item, which now works
    browser.find_element(By.ID, "id_new_item").send_keys("Comprar leche")
    browser.find_element(By.ID, "id_new_item").send_keys(Keys.ENTER)
    browser.esperar_fila_en_tabla_de_lista("1. Comprar leche")

    # Perversely, she now decides to submit a second blank list item
    browser.find_element(By.ID, "id_new_item").send_keys(Keys.ENTER)

    # She receives a similar warning on the list page
    msg = browser.wait_for(
        lambda: browser.find_element(By.CSS_SELECTOR, ".invalid-feedback")
    )
    assert msg.text == "No se admiten items vacíos en la lista"

    # And she can correct it by filling some text in
    browser.find_element(By.ID, "id_new_item").send_keys("Hacer té")
    browser.find_element(By.ID, "id_new_item").send_keys(Keys.ENTER)
    browser.esperar_fila_en_tabla_de_lista("2. Hacer té")
