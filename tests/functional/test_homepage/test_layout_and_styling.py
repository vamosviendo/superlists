import pytest

from selenium.webdriver import Keys
from selenium.webdriver.common.by import By


def test_disenio_y_estilo(browser):
    # Edith va a la página principal
    browser.get(browser.base_url)

    # La ventana de su browser está configurada a un tamaño muy específico
    browser.set_window_size(1024, 768)

    # Puede ver que la caja de entrada está bien centrada
    inputbox = browser.find_element(By.ID, "id_new_item")
    assert \
        inputbox.location["x"] + inputbox.size["width"] / 2 == \
        pytest.approx(512, abs=30)

    inputbox.send_keys("testing")
    inputbox.send_keys(Keys.ENTER)
    browser.esperar_fila_en_tabla_de_lista("1. testing")
    inputbox = browser.find_element(By.ID, "id_new_item")
    assert \
        inputbox.location["x"] + inputbox.size["width"] / 2 == \
        pytest.approx(512, abs=30)
