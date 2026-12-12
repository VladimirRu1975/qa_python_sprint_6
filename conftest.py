import pytest
from selenium import webdriver
from selenium.webdriver.firefox.options import Options

@pytest.fixture
def driver():
    options = Options()
    driver = webdriver.Firefox(options=options)
    driver.get("https://qa-scooter.praktikum-services.ru/")
    driver.maximize_window()
    
    driver.execute_script("""
        var banner = document.querySelector('.App_CookieConsent__1yUIN');
        if (banner) banner.remove();
    """)
    
    yield driver
    driver.quit()
    
    