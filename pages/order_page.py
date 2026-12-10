import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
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
        # 1. Кликаем по полю, чтобы открыть список
        input_field = self.find_element(OrderPageLocators.METRO_INPUT)
        input_field.click()
        
        # 2. Вводим название станции
        input_field.send_keys(metro)
        
        # 3. Ждем, пока список прогрузится (это займет до 5-6 секунд)
        self.wait.until(
            EC.presence_of_element_located((By.CLASS_NAME, "select-search__row"))
        )
        
        # 4. САМОЕ ВАЖНОЕ: Нажимаем стрелочку ВНИЗ, чтобы выделить первую подсказку в списке
        input_field.send_keys(Keys.ARROW_DOWN)
        
        # 5. Нажимаем ENTER, чтобы подтвердить выбор. React это увидит!
        input_field.send_keys(Keys.ENTER)
        
        # 6. Ждем, пока форма перестроится (исчезнут ошибки валидации)
        # Это ожидание именно изменения состояния, а не просто времени
        self.wait.until(
            EC.invisibility_of_element_located((By.XPATH, "//div[contains(@class, 'Input_Error')]"))
        )

    @allure.step("Заполняем телефон: {phone}")
    def fill_phone(self, phone):
        self.send_keys(OrderPageLocators.PHONE_INPUT, phone)

    @allure.step("Кликаем по кнопке 'Далее'")
    def click_next_button(self):
        self.click_via_js(OrderPageLocators.NEXT_BUTTON)

    @allure.step("Заполняем первый шаг формы заказа")
    def fill_first_step(self, name, surname, address, metro, phone):
        self.fill_name(name)
        self.fill_surname(surname)
        self.fill_address(address)
        self.fill_metro(metro)
        self.fill_phone(phone)
        self.click_next_button()
        
        # Ждем загрузки второго шага
        self.wait.until(EC.presence_of_element_located(OrderPageLocators.DATE_INPUT))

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
        # Удаляем баннер
        self.driver.execute_script("""
            var banner = document.querySelector('.App_CookieConsent__1yUIN');
            if (banner) banner.remove();
        """)
        
        # Физический клик по кнопке
        self.click_element(OrderPageLocators.SUBMIT_ORDER_BUTTON)
        
        # Ждем появления модалки
        self.wait.until(EC.visibility_of_element_located(OrderPageLocators.CONFIRM_ORDER_BUTTON))

    @allure.step("Подтверждаем заказ (клик по 'Да')")
    def click_confirm_order(self):
        button = self.find_element(OrderPageLocators.CONFIRM_ORDER_BUTTON)
        self.driver.execute_script("arguments[0].click();", button)

    @allure.step("Проверяем, что заказ оформлен")
    def is_order_success_visible(self):
        return self.wait.until(
            EC.visibility_of_element_located(OrderPageLocators.ORDER_SUCCESS_MODAL)
        ).is_displayed()
    
    