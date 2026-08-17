from selenium.webdriver import Keys
from selenium.webdriver.common.by import By

from functional_tests.base import FunctionalTest
from listas.forms import DUPLICATE_ITEM_ERROR


class ItemValidationTest(FunctionalTest):
    def get_error_element(self):
        return self.browser.find_element(By.CSS_SELECTOR, ".invalid-feedback")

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
        self.get_item_input_box().send_keys("Hacer té")
        self.wait_for(
            lambda: self.browser.find_element(By.CSS_SELECTOR, "#id_texto:valid"),
        )

        # And she can submit it successfully
        self.get_item_input_box().send_keys(Keys.ENTER)
        self.esperar_fila_en_tabla_de_lista("1. Hacer té")

        # Perversely, she now decides to submit a second blank list item
        self.get_item_input_box().send_keys(Keys.ENTER)

        # Again, the browser will not comply
        self.esperar_fila_en_tabla_de_lista("1. Hacer té")
        self.wait_for(
            lambda: self.browser.find_element(By.CSS_SELECTOR, "#id_texto:invalid")
        )

        # And she can correct it by filling some text in
        self.get_item_input_box().send_keys("Comprar leche")
        self.wait_for(
            lambda: self.browser.find_element(By.CSS_SELECTOR, "#id_texto:valid")
        )
        self.get_item_input_box().send_keys(Keys.ENTER)
        self.esperar_fila_en_tabla_de_lista("2. Comprar leche")

    def test_no_pueden_agregarse_items_duplicados_a_la_lista(self):
        # Edith goest to the home page and starts a new list
        self.browser.get(self.live_server_url)
        self.get_item_input_box().send_keys("Comprar cosas")
        self.get_item_input_box().send_keys(Keys.ENTER)
        self.esperar_fila_en_tabla_de_lista("1. Comprar cosas")

        # She accidentally tries to enter a duplicate item
        self.get_item_input_box().send_keys("Comprar cosas")
        self.get_item_input_box().send_keys(Keys.ENTER)

        # She sees a helpful error message
        self.wait_for(
            lambda: self.assertEqual(
                self.get_error_element().text,
                DUPLICATE_ITEM_ERROR
            )
        )

    def test_mensajes_de_error_se_borran_al_corregir(self):
        # Edith starts a list and causes a validation error:
        self.browser.get(self.live_server_url)
        self.get_item_input_box().send_keys("Comprar cosas")
        self.get_item_input_box().send_keys(Keys.ENTER)
        self.esperar_fila_en_tabla_de_lista("1. Comprar cosas")
        self.get_item_input_box().send_keys("Comprar cosas")
        self.get_item_input_box().send_keys(Keys.ENTER)
        self.wait_for(
            lambda: self.assertTrue(self.get_error_element().is_displayed())
        )

        # She starts typing in the input box to clear the error:
        self.get_item_input_box().send_keys("a")

        # She is pleased to see that the error message has disappeared:
        self.wait_for(
            lambda: self.assertFalse(self.get_error_element().is_displayed())
        )
