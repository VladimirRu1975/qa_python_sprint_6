import allure
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage
from locators import MainPageLocators, FaqLocators
from selenium.webdriver.common.by import By

class MainPage(BasePage):

    @allure.step("Кликаем по вопросу в FAQ номер {index}")
    def click_faq_question(self, index):
        question_locator = (By.ID, FaqLocators.QUESTION_BUTTON.format(index))
        element = self.find_element(question_locator)
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
        self.click_element(question_locator)

    @allure.step("Получаем текст ответа на вопрос номер {index}")
    def get_faq_answer_text(self, index):
        answer_locator = (By.ID, FaqLocators.ANSWER_PANEL.format(index))
        element = self.wait.until(
            EC.visibility_of_element_located(answer_locator)
        )
        return element.text

    @allure.step("Кликаем по логотипу Самоката")
    def click_scooter_logo(self):
        self.click_element(MainPageLocators.SCOOTER_LOGO)

    @allure.step("Кликаем по логотипу Яндекса")
    def click_yandex_logo(self):
        self.click_element(MainPageLocators.YANDEX_LOGO)
    
    