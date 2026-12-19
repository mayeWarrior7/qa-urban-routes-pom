from selenium import webdriver
from urban_routes_page import UrbanRoutesPage

SERVER_URL = "https://cnt-3242c215-7cbc-4887-9f1d-1a9e3f3ed25d.containerhub.tripleten-services.com/"


def test_destination_address():

    expected_address = "1300 1st St"

    driver = webdriver.Chrome()

    try:
        driver.maximize_window()
        driver.get(SERVER_URL)

        page = UrbanRoutesPage(driver)

        page.enter_to_location(expected_address)

        actual_address = page.get_to_location()

        assert actual_address == expected_address

    finally:
        driver.quit()