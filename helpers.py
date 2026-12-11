from selenium.webdriver.common.by import By

def remove_cookie_banner(driver):
    """Удаляет куки-баннер, если он есть на странице."""
    try:
        driver.execute_script("""
            var banner = document.querySelector('.App_CookieConsent__1yUIN');
            if (banner) banner.remove();
        """)
    except Exception:
        pass
    
    