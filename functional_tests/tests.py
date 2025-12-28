import os
import time

from django.contrib.staticfiles.testing import StaticLiveServerTestCase

from selenium import webdriver
from selenium.common.exceptions import WebDriverException
from selenium.webdriver import Keys
from selenium.webdriver.common.by import By

MAX_WAIT = 5


class NewVisitorTest(StaticLiveServerTestCase):
    def setUp(self):
        self.browser = webdriver.Firefox()
        if test_server := os.environ.get("TEST_SERVER"):
            self.live_server_url = "http://" + test_server
        self.lsu = str(self.live_server_url)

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
        self.browser.get(self.lsu)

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

    def test_varios_usuarios_pueden_iniciar_listas_en_urls_distintas(self):
        # Edith comienza una nueva lista de tareas pendientes
        self.browser.get(self.lsu)
        inputbox = self.browser.find_element(By.ID, "id_new_item")
        inputbox.send_keys("Comprar plumas de pavo real")
        inputbox.send_keys(Keys.ENTER)
        self.esperar_fila_en_tabla_de_lista("1. Comprar plumas de pavo real")

        # Puede ver que su lista tiene una URL única
        edith_list_url = self.browser.current_url
        self.assertRegex(edith_list_url, "/listas/.+")

        # Ahora un nuevo usuario, Francis, llega al sitio

        ## Eliminamos todas las cookies del browser
        ## como forma de simular una sesión de usuario totalmente nueva
        self.browser.delete_all_cookies()

        # Francis visita la página home. No hay señales de la lista de Edith
        self.browser.get(self.lsu)
        page_text = self.browser.find_element(By.TAG_NAME, "body").text
        self.assertNotIn("Comprar plumas de pavo real", page_text)

        # Francis inicia una nueva lista ingresando un nuevo item.
        # Es menos interesante que Edith
        inputbox = self.browser.find_element(By.ID, "id_new_item")
        inputbox.send_keys("Comprar leche")
        inputbox.send_keys(Keys.ENTER)
        self.esperar_fila_en_tabla_de_lista("1. Comprar leche")

        # Francis tiene su propia url única
        francis_list_url = self.browser.current_url
        self.assertRegex(francis_list_url, "/listas/.+")
        self.assertNotEqual(francis_list_url, edith_list_url)

        # Una vez más, no hay huellas de la lista de Edith
        page_text = self.browser.find_element(By.TAG_NAME, "body").text
        self.assertNotIn("Comprar plumas de pavo real", page_text)
        self.assertIn("Comprar leche", page_text)

        # Satisfechos ambos vuelven a dormir

    def test_disenio_y_estilo(self):
        # Edith va a la página principal
        self.browser.get(self.lsu)

        # La ventana de su browser está configurada a un tamaño muy específico
        self.browser.set_window_size(1024, 768)

        # Puede ver que la caja de entrada está bien centrada
        inputbox = self.browser.find_element(By.ID, "id_new_item")
        self.assertAlmostEqual(
            inputbox.location["x"] + inputbox.size["width"] / 2,
            512,
            delta=30,
        )
        inputbox.send_keys("testing")
        inputbox.send_keys(Keys.ENTER)
        self.esperar_fila_en_tabla_de_lista("1. testing")
        inputbox = self.browser.find_element(By.ID, "id_new_item")
        self.assertAlmostEqual(
            inputbox.location["x"] + inputbox.size["width"] / 2,
            512,
            delta=30,
        )
