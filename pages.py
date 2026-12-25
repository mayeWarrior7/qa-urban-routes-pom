from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait


class UrbanRoutesPage:

    FROM_FIELD = (By.ID, "from")
    TO_FIELD = (By.ID, "to")

    COMFORT_TARIFF = (
        By.XPATH,
        "//div[contains(text(),'Comfort')]",
    )

    ORDER_TAXI_BUTTON = (
        By.XPATH,
        "//button[contains(text(),'Pedir un taxi')]",
    )

    SELECTED_TARIFF = (
        By.XPATH,
        "//div[@class='tcard active']/div[@class='tcard-title']",
    )

    PHONE_MODAL_BUTTON = (
        By.XPATH,
        "//div[@class='np-button']/div[contains(text(),'Número de teléfono')]",
    )

    PHONE_FIELD = (By.ID, "phone")

    NEXT_PHONE_BUTTON = (By.CSS_SELECTOR, ".full")

    SMS_CODE_FIELD = (By.ID, "code")

    CONFIRM_PHONE_BUTTON = (
        By.XPATH,
        "//button[contains(text(),'Confirmar')]",
    )

    SAVED_PHONE = (By.CLASS_NAME, "np-text")

    PAYMENT_METHOD_BUTTON = (
        By.XPATH,
        "//div[@class='pp-button filled']/div[contains(text(),'Método de pago')]",
    )

    ADD_CARD_BUTTON = (
        By.XPATH,
        "//div[contains(text(),'Agregar tarjeta')]",
    )

    CARD_NUMBER_FIELD = (By.ID, "number")

    CARD_CODE_FIELD = (
        By.XPATH,
        "//input[@class='card-input' and @id='code']",
    )

    ADD_CARD_CONFIRM_BUTTON = (
        By.XPATH,
        "//button[contains(text(),'Agregar')]",
    )

    CLOSE_CARD_MODAL_BUTTON = (
        By.XPATH,
        "//div[@class='payment-picker open']//button[@class='close-button section-close']",
    )

    SAVED_PAYMENT_METHOD = (By.CLASS_NAME, "pp-value-text")

    COMMENT_FIELD = (By.ID, "comment")

    BLANKETS_TISSUES_BUTTON = (By.CLASS_NAME, "switch")

    BLANKETS_TISSUES_STATUS = (By.CLASS_NAME, "switch-input")

    ICE_CREAM_PLUS_BUTTON = (By.CLASS_NAME, "counter-plus")

    ICE_CREAM_COUNT = (By.CLASS_NAME, "counter-value")

    ORDER_TAXI_FINAL_BUTTON = (By.CLASS_NAME, "smart-button-wrapper")

    CAR_SEARCH_MODAL = (By.CLASS_NAME, "order-body")

    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def set_route(self, from_address, to_address):
        from_input = self.wait.until(EC.element_to_be_clickable(self.FROM_FIELD))
        from_input.clear()
        from_input.send_keys(from_address)

        to_input = self.wait.until(EC.element_to_be_clickable(self.TO_FIELD))
        to_input.clear()
        to_input.send_keys(to_address)

    def get_from_address(self):
        return self.driver.find_element(*self.FROM_FIELD).get_attribute("value")

    def get_to_address(self):
        return self.driver.find_element(*self.TO_FIELD).get_attribute("value")

    def select_comfort_tariff(self):
        order_btn = self.driver.find_elements(*self.ORDER_TAXI_BUTTON)
        if order_btn:
            order_btn[0].click()
        comfort = self.wait.until(EC.element_to_be_clickable(self.COMFORT_TARIFF))
        comfort.click()

    def get_selected_tariff(self):
        return self.wait.until(EC.visibility_of_element_located(self.SELECTED_TARIFF)).text

    def set_phone_number(self, phone_number, code_retriever):
        self.wait.until(EC.element_to_be_clickable(self.PHONE_MODAL_BUTTON)).click()
        phone_input = self.wait.until(EC.element_to_be_clickable(self.PHONE_FIELD))
        phone_input.clear()
        phone_input.send_keys(phone_number)

        self.wait.until(EC.element_to_be_clickable(self.NEXT_PHONE_BUTTON)).click()

        code = code_retriever(self.driver)
        code_input = self.wait.until(EC.element_to_be_clickable(self.SMS_CODE_FIELD))
        code_input.clear()
        code_input.send_keys(code)

        self.wait.until(EC.element_to_be_clickable(self.CONFIRM_PHONE_BUTTON)).click()

    def get_saved_phone(self):
        return self.wait.until(EC.visibility_of_element_located(self.SAVED_PHONE)).text

    def add_credit_card(self, card_number, card_code):
        self.wait.until(EC.element_to_be_clickable(self.PAYMENT_METHOD_BUTTON)).click()
        self.wait.until(EC.element_to_be_clickable(self.ADD_CARD_BUTTON)).click()

        number_input = self.wait.until(EC.element_to_be_clickable(self.CARD_NUMBER_FIELD))
        number_input.clear()
        number_input.send_keys(card_number)

        code_input = self.wait.until(EC.element_to_be_clickable(self.CARD_CODE_FIELD))
        code_input.clear()
        code_input.send_keys(card_code)

        # Cambia el foco para habilitar el botón "Agregar" si aplica
        code_input.send_keys("\t")
        self.wait.until(EC.element_to_be_clickable(self.ADD_CARD_CONFIRM_BUTTON)).click()
        self.wait.until(EC.element_to_be_clickable(self.CLOSE_CARD_MODAL_BUTTON)).click()

    def get_saved_payment_method(self):
        return self.wait.until(EC.visibility_of_element_located(self.SAVED_PAYMENT_METHOD)).text

    def set_comment(self, comment):
        comment_input = self.wait.until(EC.element_to_be_clickable(self.COMMENT_FIELD))
        comment_input.clear()
        comment_input.send_keys(comment)

    def get_comment(self):
        return self.driver.find_element(*self.COMMENT_FIELD).get_attribute("value")

    def toggle_blankets_and_tissues(self):
        switch_btn = self.wait.until(EC.element_to_be_clickable(self.BLANKETS_TISSUES_BUTTON))
        switch_btn.click()

    def is_blankets_and_tissues_selected(self):
        status = self.driver.find_element(*self.BLANKETS_TISSUES_STATUS)
        return status.is_selected()

    def add_ice_cream(self, count):
        plus_btn = self.wait.until(EC.element_to_be_clickable(self.ICE_CREAM_PLUS_BUTTON))
        for _ in range(count):
            plus_btn.click()

    def get_ice_cream_count(self):
        return int(self.wait.until(EC.visibility_of_element_located(self.ICE_CREAM_COUNT)).text)

    def order_taxi(self):
        self.wait.until(EC.element_to_be_clickable(self.ORDER_TAXI_FINAL_BUTTON)).click()

    def is_car_search_modal_visible(self):
        return self.wait.until(EC.visibility_of_element_located(self.CAR_SEARCH_MODAL)).is_displayed()
