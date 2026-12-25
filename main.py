from selenium import webdriver
from selenium.webdriver.chrome.options import Options

import data
from helpers import is_url_reachable, retrieve_phone_code
from pages import UrbanRoutesPage


class TestUrbanRoutes:

    @classmethod
    def setup_class(cls):
        options = Options()
        options.set_capability("goog:loggingPrefs", {"performance": "ALL"})

        cls.driver = webdriver.Chrome(options=options)
        cls.driver.implicitly_wait(5)
        cls.driver.get(data.URBAN_ROUTES_URL)
        cls.page = UrbanRoutesPage(cls.driver)

    @classmethod
    def teardown_class(cls):
        cls.driver.quit()

    def test_set_route(self):
        assert is_url_reachable(data.URBAN_ROUTES_URL)
        self.page.set_route(data.ADDRESS_FROM, data.ADDRESS_TO)
        assert self.page.get_from_address() == data.ADDRESS_FROM
        assert self.page.get_to_address() == data.ADDRESS_TO

    def test_select_comfort_tariff(self):
        self.page.select_comfort_tariff()
        assert "Comfort" in self.page.get_selected_tariff()

    def test_set_phone_number(self):
        self.page.set_phone_number(data.PHONE_NUMBER, retrieve_phone_code)
        assert self.page.get_saved_phone() == data.PHONE_NUMBER

    def test_add_credit_card(self):
        self.page.add_credit_card(data.CARD_NUMBER, data.CARD_CODE)
        assert "Tarjeta" in self.page.get_saved_payment_method()

    def test_set_comment(self):
        self.page.set_comment(data.ROUTE_COMMENT)
        assert self.page.get_comment() == data.ROUTE_COMMENT

    def test_blankets_and_tissues(self):
        self.page.toggle_blankets_and_tissues()
        assert self.page.is_blankets_and_tissues_selected() is True

    def test_order_two_ice_creams(self):
        self.page.add_ice_cream(data.ICE_CREAM_COUNT)
        assert self.page.get_ice_cream_count() == data.ICE_CREAM_COUNT

    def test_car_search_modal(self):
        self.page.order_taxi()
        assert self.page.is_car_search_modal_visible() is True
