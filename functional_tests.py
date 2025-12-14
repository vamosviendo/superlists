import unittest
from selenium import webdriver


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

        # Se la invita a cargar una tarea inmediatamente
        self.fail("Terminar el test!")

        # Tipea "Comprar plumas de pavo real" en una caja de texto

        # Cuando pulsa enter, la página se actualiza y ahora muestra
        # "1: Comprar plumas de pavo real" como item de una lista de tareas

        # Todavía hay una caja de texto invitándola a agregar otro item.
        # Ingresa "Usar plumas de pavo real para hacer una mosca"

        # La página vuelva a actualizarse, y ahora muestra ambos items en su lista

        # Satisfecha, se vuelve a la cama.


if __name__ == "__main__":
    unittest.main()
