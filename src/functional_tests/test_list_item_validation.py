from selenium.webdriver import Keys
from selenium.webdriver.common.by import By

from functional_tests.base import FunctionalTest


class ItemValidationTest(FunctionalTest):
    def test_no_pueden_agregarse_items_vacios_a_la_lista(self):
        # Edith goes to the home page and accidentally tries to submit
        # an empty list item. She hits Enter on the empty input box
        self.browser.get(self.live_server_url)
        self.get_item_input_box().send_keys(Keys.ENTER)

        # The browser intercepts the request, and does not load the list page
        self.wait_for(
            lambda: self.browser.find_element(By.CSS_SELECTOR, "#id_texto:invalid"),
        )

        # She tries again with some text for the item and the error disappears
        self.get_item_input_box().send_keys("Comprar leche")
        self.wait_for(
            lambda: self.browser.find_element(By.CSS_SELECTOR, "#id_texto:valid"),
        )

        # And she can submit it successfully
        self.get_item_input_box().send_keys(Keys.ENTER)
        self.esperar_fila_en_tabla_de_lista("1. Comprar leche")

        # Perversely, she now decides to submit a second blank list item
        self.get_item_input_box().send_keys(Keys.ENTER)

        # Again, the browser will not comply
        self.esperar_fila_en_tabla_de_lista("1. Comprar leche")
        self.wait_for(
            lambda: self.browser.find_element(By.CSS_SELECTOR, "#id_texto:invalid")
        )

        # And she can correct it by filling some text in
        self.get_item_input_box().send_keys("Hacer té")
        self.wait_for(
            lambda: self.browser.find_element(By.CSS_SELECTOR, "#id_texto:valid")
        )
        self.get_item_input_box().send_keys(Keys.ENTER)
        self.esperar_fila_en_tabla_de_lista("2. Hacer té")
