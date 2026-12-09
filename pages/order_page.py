import allure
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from pages.base_page import BasePage
from locators import OrderPageLocators

class OrderPage(BasePage):

    @allure.step("Заполняем имя: {name}")
    def fill_name(self, name):
        self.find_element(OrderPageLocators.NAME_INPUT).send_keys(name)

    @allure.step("Заполняем фамилию: {surname}")
    def fill_surname(self, surname):
        self.find_element(OrderPageLocators.SURNAME_INPUT).send_keys(surname)

    @allure.step("Заполняем адрес: {address}")
    def fill_address(self, address):
        self.find_element(OrderPageLocators.ADDRESS_INPUT).send_keys(address)

    @allure.step("Выбираем станцию метро: {metro}")
    def fill_metro(self, metro):
        input_field = self.find_element(OrderPageLocators.METRO_INPUT)
        # Скроллим к полю
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", input_field)
        input_field.click()
        input_field.send_keys(metro)
        
        # Ждем до 20 секунд появления ЛЮБОГО элемента выпадающего списка (Order_SelectOption)
        wait = WebDriverWait(self.driver, 20)
        try:
            wait.until(
                EC.presence_of_element_located((By.XPATH, "//div[contains(@class, 'Order_SelectOption')]"))
            )
        except Exception:
            pass # Если список не появился (баг сайта), идем дальше

        # Выбираем первую подсказку
        input_field.send_keys(Keys.ARROW_DOWN)
        time.sleep(0.5)
        input_field.send_keys(Keys.ENTER)
        time.sleep(2) # Ждем, чтобы форма обновилась

    @allure.step("Заполняем телефон: {phone}")
    def fill_phone(self, phone):
        # УВЕЛИЧИВАЕМ ОЖИДАНИЕ ДО 30 СЕКУНД
        phone_input = WebDriverWait(self.driver, 30).until(
            EC.presence_of_element_located(OrderPageLocators.PHONE_INPUT)
        )
        phone_input.send_keys(phone)

    @allure.step("Кликаем по кнопке 'Далее'")
    def click_next_button(self):
        button = self.find_element(OrderPageLocators.NEXT_BUTTON)
        self.driver.execute_script("arguments[0].click();", button)

    @allure.step("Заполняем первый шаг формы заказа")
    def fill_first_step(self, name, surname, address, metro, phone):
        # 1. ПРИНУДИТЕЛЬНО УДАЛЯЕМ КУКИ-БАННЕР (даже если его не видно)
        try:
            self.driver.execute_script("""
                var cookieBanner = document.querySelector('.App_CookieConsent__1yUIN');
                if (cookieBanner) {
                    cookieBanner.remove();
                }
            """)
        except Exception:
            pass # Если баннера нет, идем дальше

        # 2. Теперь заполняем форму
        self.fill_name(name)
        self.fill_surname(surname)
        self.fill_address(address)
        self.fill_metro(metro)
        self.fill_phone(phone)
        time.sleep(1)
        self.click_next_button()
        
        WebDriverWait(self.driver, 30).until(
            EC.presence_of_element_located(OrderPageLocators.DATE_INPUT)
        )

    @allure.step("Выбираем дату доставки")
    def fill_date(self, date):
        date_input = self.find_element(OrderPageLocators.DATE_INPUT)
        date_input.click()
        date_input.send_keys(date)
        date_input.send_keys(Keys.ENTER)

    @allure.step("Выбираем срок аренды")
    def choose_rental_period(self):
        self.click_element(OrderPageLocators.RENTAL_PERIOD_DROPDOWN)
        self.click_element(OrderPageLocators.RENTAL_PERIOD_OPTION)

    @allure.step("Выбираем цвет самоката")
    def choose_color(self):
        self.click_element(OrderPageLocators.COLOR_BLACK_CHECKBOX)

    @allure.step("Кликаем по кнопке 'Заказать'")
    def click_submit_order(self):
        button = self.find_element(OrderPageLocators.SUBMIT_ORDER_BUTTON)
        self.driver.execute_script("arguments[0].click();", button)
        time.sleep(1)  # Даем время модалке открыться

    @allure.step("Подтверждаем заказ в модальном окне")
    def click_confirm_order(self):
        button = WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(OrderPageLocators.CONFIRM_ORDER_BUTTON)
        )
        self.driver.execute_script("arguments[0].click();", button)

    @allure.step("Проверяем, что заказ оформлен")
    def is_order_success_visible(self):
        return WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(OrderPageLocators.ORDER_SUCCESS_MODAL)
        ).is_displayed()
    
    