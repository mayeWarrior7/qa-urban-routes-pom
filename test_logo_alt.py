from selenium import webdriver
from urban_routes_page import UrbanRoutesPage

# Reemplaza esta dirección por la URL real de tu servidor
SERVER_URL = "https://cnt-3242c215-7cbc-4887-9f1d-1a9e3f3ed25d.containerhub.tripleten-services.com/"


def test_logo_alt():
    driver = webdriver.Chrome()

    try:
        driver.maximize_window()
        driver.get(SERVER_URL)

        # Crear el objeto de página
        page = UrbanRoutesPage(driver)

        # Obtener el atributo alt del logotipo
        actual_alt = page.get_logo_alt()

        # Comprobar el texto alternativo
        assert actual_alt == "Routes"

    finally:
        driver.quit()