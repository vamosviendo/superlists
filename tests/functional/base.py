import time

from selenium import webdriver
from selenium.common import WebDriverException
from selenium.webdriver.common.by import By


MAX_WAIT = 5


class MiFirefox(webdriver.Firefox):
    def __init__(self, base_url, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.base_url = base_url

    def wait_for(self, fn):
        start_time = time.time()
        while True:
            try:
                return fn()
            except (AssertionError, WebDriverException):
                if time.time() - start_time > MAX_WAIT:
                    raise
                time.sleep(0.5)

    def esperar_fila_en_tabla_de_lista(self, texto):
        start_time = time.time()
        while True:
            try:
                table = self.find_element(By.ID, "id_list_table")
                rows = table.find_elements(By.TAG_NAME, "tr")
                assert texto in [row.text for row in rows]
                return
            except (AssertionError, WebDriverException):
                if time.time() - start_time > MAX_WAIT:
                    raise
                time.sleep(0.5)

    def get_item_input_box(self):
        return self.find_element(By.ID, "id_texto")

    def get_error_element(self):
        return self.find_element(By.CSS_SELECTOR, ".invalid-feedback")
