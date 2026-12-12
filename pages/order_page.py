import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from pages.base_page import BasePage
from locators import OrderPageLocators

class OrderPage(BasePage):

    @allure.step("Заполняем имя: {name}")
    def fill_name(self, name):
        self.send_keys(OrderPageLocators.NAME_INPUT, name)

    @allure.step("Заполняем фамилию: {surname}")
    def fill_surname(self, surname):
        self.send_keys(OrderPageLocators.SURNAME_INPUT, surname)

    @allure.step("Заполняем адрес: {address}")
    def fill_address(self, address):
        self.send_keys(OrderPageLocators.ADDRESS_INPUT, address)

    @allure.step("Выбираем станцию метро: {metro}")
    def fill_metro(self, metro):
        input_field = self.find_element(OrderPageLocators.METRO_INPUT)
        input_field.click()
        input_field.send_keys(metro)
        self.wait_for_element_visible((By.CLASS_NAME, "select-search__row"))
        input_field.send_keys(Keys.ARROW_DOWN)
        input_field.send_keys(Keys.ENTER)
        self.wait_for_element_invisible((By.XPATH, "//div[contains(@class, 'Input_Error')]"))

    @allure.step("Заполняем телефон: {phone}")
    def fill_phone(self, phone):
        phone_input = self.wait_for_element_visible(OrderPageLocators.PHONE_INPUT)
        phone_input.send_keys(phone)

    @allure.step("Кликаем по кнопке 'Далее'")
    def click_next_button(self):
        self.click_element(OrderPageLocators.NEXT_BUTTON)

    @allure.step("Заполняем первый шаг формы заказа")
    def fill_first_step(self, name, surname, address, metro, phone):
        self.fill_name(name)
        self.fill_surname(surname)
        self.fill_address(address)
        self.fill_metro(metro)
        self.fill_phone(phone)
        self.click_next_button()
        self.wait_for_element_visible(OrderPageLocators.DATE_INPUT)

    @allure.step("Выбираем дату доставки: {date}")
    def fill_date(self, date):
        self.click_element(OrderPageLocators.DATE_INPUT)
        self.send_keys(OrderPageLocators.DATE_INPUT, date)
        self.find_element(OrderPageLocators.DATE_INPUT).send_keys(Keys.ENTER)

    @allure.step("Выбираем срок аренды")
    def choose_rental_period(self):
        self.click_element(OrderPageLocators.RENTAL_PERIOD_DROPDOWN)
        self.click_element(OrderPageLocators.RENTAL_PERIOD_OPTION)

    @allure.step("Выбираем цвет самоката")
    def choose_color(self):
        self.click_element(OrderPageLocators.COLOR_BLACK_CHECKBOX)

    @allure.step("Кликаем по кнопке 'Заказать'")
    def click_submit_order(self):
        self.remove_cookie_banner()
        self.click_element(OrderPageLocators.SUBMIT_ORDER_BUTTON)
        self.wait_for_element_visible(OrderPageLocators.CONFIRM_ORDER_BUTTON)

    @allure.step("Подтверждаем заказ (клик по 'Да')")
    def click_confirm_order(self):
        self.click_via_js(OrderPageLocators.CONFIRM_ORDER_BUTTON)

    @allure.step("Проверяем, что заказ оформлен")
    def is_order_success_visible(self):
        return self.wait_for_element_visible(OrderPageLocators.ORDER_SUCCESS_MODAL).is_displayed()

    @allure.step("Проверяем, что открыта страница заказа")
    def is_order_page_opened(self):
        return self.wait_for_element_visible(OrderPageLocators.NAME_INPUT).is_displayed()
    
    