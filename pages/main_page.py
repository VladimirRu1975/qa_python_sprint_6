import allure
from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from locators import MainPageLocators, FaqLocators

class MainPage(BasePage):

    @allure.step("Кликаем по вопросу в FAQ номер {index}")
    def click_faq_question(self, index):
        question_locator = (By.ID, FaqLocators.QUESTION_BUTTON.format(index))
        self.click_via_js(question_locator)

    @allure.step("Получаем текст ответа на вопрос номер {index}")
    def get_faq_answer_text(self, index):
        answer_locator = (By.ID, FaqLocators.ANSWER_PANEL.format(index))
        return self.wait_for_element_visible(answer_locator).text

    @allure.step("Кликаем по верхней кнопке 'Заказать'")
    def click_order_button_top(self):
        self.click_via_js(MainPageLocators.ORDER_BUTTON_TOP)

    @allure.step("Кликаем по нижней кнопке 'Заказать'")
    def click_order_button_bottom(self):
        self.click_via_js(MainPageLocators.ORDER_BUTTON_BOTTOM)

    @allure.step("Кликаем по логотипу Самоката")
    def click_scooter_logo(self):
        self.click_element(MainPageLocators.SCOOTER_LOGO)

    @allure.step("Кликаем по логотипу Яндекса")
    def click_yandex_logo(self):
        self.click_element(MainPageLocators.YANDEX_LOGO)

    @allure.step("Проверяем, что открыта главная страница")
    def is_main_page_opened(self):
        # Проверяем наличие верхней кнопки "Заказать" (она есть только на главной)
        return self.wait_for_element_visible(MainPageLocators.ORDER_BUTTON_TOP).is_displayed()
    
    