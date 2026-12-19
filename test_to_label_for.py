from selenium import webdriver
from urban_routes_page import UrbanRoutesPage

# Reemplaza SERVER URL por la dirección real de TripleTen
SERVER_URL = "https://cnt-3242c215-7cbc-4887-9f1d-1a9e3f3ed25d.containerhub.tripleten-services.com/"


def test_to_label_for():
    expected_address = "1300 1st St"
    driver = webdriver.Chrome()

    try:
        driver.maximize_window()
        driver.get(SERVER_URL)

        # Crear el objeto de página
        page = UrbanRoutesPage(driver)

        # Escribir la dirección en Hasta
        page.enter_to_location(expected_address)

        # Comprobar el atributo for de la etiqueta
        assert page.get_to_label_for() == "to"

        # Comprobar la dirección ingresada
        assert page.get_to_location() == expected_address

    finally:
        driver.quit()