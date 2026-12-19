from selenium import webdriver
from urban_routes_page import UrbanRoutesPage

SERVER_URL = "https://cnt-3242c215-7cbc-4887-9f1d-1a9e3f3ed25d.containerhub.tripleten-services.com/"


def test_return_route_addresses():
    from_address = "1300 1st St"
    to_address = "East 2nd Street, 601"

    driver = webdriver.Chrome()

    try:
        driver.maximize_window()
        driver.get(SERVER_URL)

        # Crear el objeto de página
        page = UrbanRoutesPage(driver)

        # Ingresar ambas direcciones con un solo método
        print("PASO 1: Ingresando dirección Desde")

        page.enter_from_location(from_address)

        print("PASO 2: Ingresando dirección Hasta")

        page.enter_to_location(to_address)

        print("PASO 3: Direcciones ingresadas correctamente")

        # Verificar las direcciones ingresadas
        assert page.get_from_location() == from_address
        assert page.get_to_location() == to_address

    finally:
        driver.quit()