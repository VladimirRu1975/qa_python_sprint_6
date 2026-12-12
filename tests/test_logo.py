import allure
from pages.main_page import MainPage
from pages.order_page import OrderPage
from locators import MainPageLocators

@allure.epic("UI-тестирование")
@allure.feature("Логотипы")
class TestLogo:
    @allure.title("Переход на главную по клику на логотип Самоката")
    def test_scooter_logo(self, driver):
        main_page = MainPage(driver)
        order_page = OrderPage(driver)
        
        # 1. Переходим на страницу заказа
        main_page.click_order_button(MainPageLocators.ORDER_BUTTON_TOP)
        assert order_page.is_order_page_opened()
        
        # 2. Кликаем по логотипу Самоката
        main_page.click_scooter_logo()
        
        # 3. Проверяем, что вернулись на главную (появился заголовок FAQ)
        assert main_page.is_main_page_opened()

    @allure.title("Переход на Дзен по клику на логотип Яндекса")
    def test_yandex_logo(self, driver):
        main_page = MainPage(driver)
        main_page.click_yandex_logo()
        main_page.switch_to_new_window()
        main_page.wait_for_url_contains("dzen.ru")
        assert "dzen.ru" in main_page.get_current_url()
        
        