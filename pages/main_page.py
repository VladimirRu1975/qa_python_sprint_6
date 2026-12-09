import allure
from pages.base_page import BasePage
from locators import MainPageLocators, FaqLocators
from selenium.webdriver.common.by import By

class MainPage(BasePage):
    
    @allure.step("Кликаем по верхней кнопке 'Заказать'")
    def click_order_button_top(self):
        self.click_element(MainPageLocators.ORDER_BUTTON_TOP)
        
    @allure.step("Кликаем по нижней кнопке 'Заказать'")
    def click_order_button_bottom(self):
        # Находим кнопку
        button = self.find_element(MainPageLocators.ORDER_BUTTON_BOTTOM)
        # Скроллим до нее и кликаем через JS (обходит любые перекрытия)
        self.driver.execute_script("arguments[0].scrollIntoView();", button)
        self.driver.execute_script("arguments[0].click();", button)

    @allure.step("Кликаем по вопросу в FAQ номер {index}")
    def click_faq_question(self, index):
        # Подставляем номер индекса в шаблон ID
        question_locator = (By.ID, FaqLocators.QUESTION_BUTTON.format(index))
        # Скроллим к вопросу, так как он может быть не виден
        element = self.find_element(question_locator)
        self.driver.execute_script("arguments[0].scrollIntoView();", element)
        self.click_element(question_locator)

    @allure.step("Получаем текст ответа на вопрос номер {index}")
    def get_faq_answer_text(self, index):
        answer_locator = (By.ID, FaqLocators.ANSWER_PANEL.format(index))
        # Используем новый метод, который ждет видимости
        element = self.find_visible_element(answer_locator)
        return element.text
    
    