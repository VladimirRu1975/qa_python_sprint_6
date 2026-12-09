import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

@pytest.fixture
def driver():
    # Настройки для стабильной работы Chrome
    options = Options()
    options.add_argument("--window-size=1920,1080")
    
    driver = webdriver.Chrome(options=options)
    # Открываем главную страницу Самоката
    driver.get("https://qa-scooter.praktikum-services.ru/")
    
    yield driver
    
    driver.quit()
    
    