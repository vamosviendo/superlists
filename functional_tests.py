import time
import unittest
from selenium import webdriver
from selenium.webdriver import Keys
from selenium.webdriver.common.by import By


class NewVisitorTest(unittest.TestCase):
    def setUp(self):
        self.browser = webdriver.Firefox()

    def tearDown(self):
        self.browser.quit()

    def test_puede_empezar_una_lista_de_tareas(self):
        # Edith oyó sobre una nueva app de tareas pendientes online
        # Va a mirar su homepage
        self.browser.get("http://localhost:8000")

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
        time.sleep(1)

        table = self.browser.find_element(By.ID, "id_list_table")
        rows = table.find_elements(By.TAG_NAME, "tr")
        self.assertTrue(
            any(row.text == "1. Comprar plumas de pavo real" for row in rows),
            f"Nueva tarea pendiente no aparece en la tabla. El contenido de la tabla es: \n{table.text}"
        )

        # Todavía hay una caja de texto invitándola a agregar otro item.
        # Ingresa "Usar plumas de pavo real para hacer una mosca"
        inputbox = self.browser.find_element(By.ID, "id_new_item")
        inputbox.send_keys("Usar plumas de pavo real para hacer una mosca")
        inputbox.send_keys(Keys.ENTER)
        time.sleep(1)

        # La página vuelva a actualizarse, y ahora muestra ambos items en su lista
        table = self.browser.find_element(By.ID, "id_list_table")
        rows = table.find_elements(By.TAG_NAME, "tr")
        self.assertIn(
            "2. Usar plumas de pavo real para hacer una mosca",
            [row.text for row in rows]
        )
        self.assertIn(
            "1. Comprar plumas de pavo real",
            [row.text for row in rows]
        )

        # Satisfecha, se vuelve a la cama.


if __name__ == "__main__":
    unittest.main()
