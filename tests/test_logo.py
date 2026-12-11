import allure
from selenium.webdriver.common.by import By
from pages.main_page import MainPage
from pages.order_page import OrderPage
from locators import MainPageLocators

@allure.feature("Логотипы")
class TestLogo:

    @allure.title("Переход на главную по клику на логотип Самоката со страницы заказа")
    def test_scooter_logo(self, driver):
        main_page = MainPage(driver)
        order_page = OrderPage(driver)

        # 1. Переходим на страницу заказа
        main_page.click_via_js(MainPageLocators.ORDER_BUTTON_TOP)
        
        # Ждем, пока загрузится форма заказа (поле Имя)
        order_page.wait_for_element_visible((By.XPATH, "//input[@placeholder='* Имя']"))

        # 2. Кликаем по логотипу Самоката
        main_page.click_scooter_logo()

        # 3. Проверяем, что вернулись на главную
        main_page.wait_for_url_contains("qa-scooter")
        assert "qa-scooter" in main_page.get_current_url()

    @allure.title("Переход на Дзен по клику на логотип Яндекса")
    def test_yandex_logo(self, driver):
        main_page = MainPage(driver)
        main_page.click_yandex_logo()
        
        # Переключаемся на новую вкладку через метод страницы
        main_page.switch_to_new_window()
        main_page.wait_for_url_contains("dzen.ru")
        assert "dzen.ru" in main_page.get_current_url()
        
        