import allure
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    @allure.step("Найти элемент: {locator}")
    def find_element(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator))

    @allure.step("Кликнуть по элементу: {locator}")
    def click_element(self, locator):
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.click()

    @allure.step("Кликнуть через JS по элементу: {locator}")
    def click_via_js(self, locator):
        element = self.wait.until(EC.presence_of_element_located(locator))
        self.driver.execute_script("arguments[0].click();", element)

    @allure.step("Ввести текст '{text}' в поле: {locator}")
    def send_keys(self, locator, text):
        element = self.wait.until(EC.visibility_of_element_located(locator))
        element.send_keys(text)

    @allure.step("Ждать появления элемента: {locator}")
    def wait_for_element_visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    @allure.step("Ждать исчезновения элемента: {locator}")
    def wait_for_element_invisible(self, locator):
        self.wait.until(EC.invisibility_of_element_located(locator))

    @allure.step("Удалить куки-баннер")
    def remove_cookie_banner(self):
        self.driver.execute_script("""
            var banner = document.querySelector('.App_CookieConsent__1yUIN');
            if (banner) banner.remove();
        """)

    @allure.step("Переключиться на новую вкладку")
    def switch_to_new_window(self):
        self.driver.switch_to.window(self.driver.window_handles[-1])

    @allure.step("Получить текущий URL")
    def get_current_url(self):
        return self.driver.current_url

    @allure.step("Ждать, пока URL содержит '{text}'")
    def wait_for_url_contains(self, text):
        self.wait.until(lambda d: text in d.current_url)
        
        