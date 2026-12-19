from selenium import webdriver
from urban_routes_page import UrbanRoutesPage

SERVER_URL = "https://cnt-3242c215-7cbc-4887-9f1d-1a9e3f3ed25d.containerhub.tripleten-services.com/"


def test_camping_step():
    from_address = "East 2nd Street, 601"
    to_address = "1300 1st St"
    expected_car_name = "Audi A3 Sedan"

    driver = webdriver.Chrome()

    try:
        driver.maximize_window()
        driver.get(SERVER_URL)

        page = UrbanRoutesPage(driver)

        page.choose_camping_car(from_address, to_address)

        actual_car_name = page.get_car_name()

        assert actual_car_name == expected_car_name

    finally:
        driver.quit()