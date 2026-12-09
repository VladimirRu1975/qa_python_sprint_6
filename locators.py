from selenium.webdriver.common.by import By

class MainPageLocators:
    # Верхняя кнопка «Заказать» (в шапке)
    ORDER_BUTTON_TOP = (By.XPATH, "//div[contains(@class, 'Header_Nav')]//button[text()='Заказать']")
    
    # Нижняя кнопка «Заказать» (внизу страницы)
    ORDER_BUTTON_BOTTOM = (By.XPATH, "//div[contains(@class, 'Home_FinishButton')]//button[text()='Заказать']")

class FaqLocators:
    # Шаблоны для вопросов и ответов (мы будем подставлять туда номер индекса)
    # Например, для 0-го вопроса: accordion__heading-0
    QUESTION_BUTTON = "accordion__heading-{}"
    ANSWER_PANEL = "accordion__panel-{}"
    
    