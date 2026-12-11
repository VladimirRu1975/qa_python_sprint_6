import pytest
from selenium import webdriver
from selenium.webdriver.firefox.options import Options
from helpers import remove_cookie_banner  # <-- Импорт

@pytest.fixture
def driver():
    options = Options()
    driver = webdriver.Firefox(options=options)
    driver.maximize_window()
    driver.get("https://qa-scooter.praktikum-services.ru/")
    
    # Вызываем общую функцию удаления баннера
    remove_cookie_banner(driver)
    
    yield driver
    driver.quit()
    
    