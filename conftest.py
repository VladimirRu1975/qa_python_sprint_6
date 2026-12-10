import pytest
from selenium import webdriver
from selenium.webdriver.firefox.options import Options

@pytest.fixture
def driver():
    options = Options()
    
    driver = webdriver.Firefox(options=options)
    driver.maximize_window()
    driver.get("https://qa-scooter.praktikum-services.ru/")
    
    # Удаляем баннер с куки через JS (навсегда)
    try:
        driver.execute_script("""
            var cookieBanner = document.querySelector('.App_CookieConsent__1yUIN');
            if (cookieBanner) {
                cookieBanner.remove();
            }
        """)
    except Exception:
        pass 
    
    yield driver
    driver.quit()
    
    