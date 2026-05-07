from selenium.webdriver import Keys
from selenium.webdriver.common.by import By

from functional_tests.base import FunctionalTest


class LayoutAndStylingTest(FunctionalTest):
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
