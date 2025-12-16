import time

from django.test import LiveServerTestCase

from selenium import webdriver
from selenium.common.exceptions import WebDriverException
from selenium.webdriver import Keys
from selenium.webdriver.common.by import By

MAX_WAIT = 5


class NewVisitorTest(LiveServerTestCase):
    def setUp(self):
        self.browser = webdriver.Firefox()

    def tearDown(self):
        self.browser.quit()

    def esperar_fila_en_tabla_de_lista(self, texto):
        start_time = time.time()
        while True:
            try:
                table = self.browser.find_element(By.ID, "id_list_table")
                rows = table.find_elements(By.TAG_NAME, "tr")
                self.assertIn(texto, [row.text for row in rows])
                return
            except (AssertionError, WebDriverException):
                if time.time() - start_time > MAX_WAIT:
                    raise
                time.sleep(0.5)

    def test_puede_empezar_una_lista_de_tareas(self):
        # Edith oyó sobre una nueva app de tareas pendientes online
        # Va a mirar su homepage
        self.browser.get(self.live_server_url)

        # Observa que el título y el encabezado de la página mencionan listas de tareas
        self.assertIn("tareas pendientes", self.browser.title)
        header_text = self.browser.find_element(By.TAG_NAME, "h1").text
        self.assertIn("tareas pendientes", header_text)

        # Se la invita a cargar una tarea inmediatamente
        inputbox = self.browser.find_element(By.ID, "id_new_item")
        self.assertEqual(inputbox.get_attribute("placeholder"), "Ingrese una tarea pendiente")

        # Tipea "Comprar plumas de pavo real" en una caja de texto
        inputbox.send_keys("Comprar plumas de pavo real")

        # Cuando pulsa enter, la página se actualiza y ahora muestra
        # "1: Comprar plumas de pavo real" como item de una lista de tareas
        inputbox.send_keys(Keys.ENTER)
        self.esperar_fila_en_tabla_de_lista("1. Comprar plumas de pavo real")

        # Todavía hay una caja de texto invitándola a agregar otro item.
        # Ingresa "Usar plumas de pavo real para hacer una mosca"
        inputbox = self.browser.find_element(By.ID, "id_new_item")
        inputbox.send_keys("Usar plumas de pavo real para hacer una mosca")
        inputbox.send_keys(Keys.ENTER)

        # La página vuelva a actualizarse, y ahora muestra ambos items en su lista
        self.esperar_fila_en_tabla_de_lista("2. Usar plumas de pavo real para hacer una mosca")
        self.esperar_fila_en_tabla_de_lista("1. Comprar plumas de pavo real")

        # Satisfecha, se vuelve a la cama.
