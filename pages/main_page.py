import allure
from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from locators import MainPageLocators, FaqLocators

class MainPage(BasePage):

    @allure.step("Кликаем по вопросу в FAQ номер {index}")
    def click_faq_question(self, index):
        question_locator = (By.ID, FaqLocators.QUESTION_BUTTON.format(index))
        self.click_element(question_locator)

    @allure.step("Получаем текст ответа на вопрос номер {index}")
    def get_faq_answer_text(self, index):
        answer_locator = (By.ID, FaqLocators.ANSWER_PANEL.format(index))
        return self.wait_for_element_visible(answer_locator).text

    @allure.step("Кликаем по логотипу Самоката")
    def click_scooter_logo(self):
        self.click_element(MainPageLocators.SCOOTER_LOGO)

    @allure.step("Кликаем по логотипу Яндекса")
    def click_yandex_logo(self):
        self.click_element(MainPageLocators.YANDEX_LOGO)
    
    