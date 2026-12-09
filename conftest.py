import pytest
import time
from selenium import webdriver
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.support.wait import WebDriverWait

@pytest.fixture
def driver():
    # Настройки для Firefox
    options = Options()
    # options.add_argument("--headless") # Раскомментируй, если захочешь запускать без окна
    
    driver = webdriver.Firefox(options=options)
    driver.maximize_window()
    driver.get("https://qa-scooter.praktikum-services.ru/")
    
    # Пытаемся нажать кнопку "Принять" у куки-баннера (в Firefox она тоже может быть)
    try:
        from selenium.webdriver.common.by import By
        driver.find_element(By.XPATH, "//button[text()='Принять']").click()
    except Exception:
        pass 
    
    yield driver
    driver.quit()
    
    