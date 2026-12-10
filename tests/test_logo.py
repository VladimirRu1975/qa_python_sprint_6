import allure
from pages.main_page import MainPage

@allure.feature("Логотипы")
class TestLogo:
    @allure.title("Переход на главную по клику на логотип Самоката")
    def test_scooter_logo(self, driver):
        main_page = MainPage(driver)
        main_page.click_scooter_logo()
        # Проверяем, что мы на главной (URL содержит qa-scooter)
        assert "qa-scooter" in driver.current_url

    @allure.title("Переход на Дзен по клику на логотип Яндекса")
    def test_yandex_logo(self, driver):
        main_page = MainPage(driver)
        main_page.click_yandex_logo()
        
        # Переключаемся на новую вкладку
        driver.switch_to.window(driver.window_handles[-1])
        # Ждем загрузки Дзена (до 15 секунд)
        main_page.wait.until(lambda d: "dzen.ru" in d.current_url)
        assert "dzen.ru" in driver.current_url
        
        