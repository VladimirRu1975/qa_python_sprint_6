from selenium.webdriver.common.by import By

class MainPageLocators:
    # Верхняя кнопка «Заказать» (в шапке)
    ORDER_BUTTON_TOP = (By.XPATH, "//div[contains(@class, 'Header_Nav')]//button[text()='Заказать']")
    # Нижняя кнопка «Заказать» (внизу страницы)
    ORDER_BUTTON_BOTTOM = (By.XPATH, "//div[contains(@class, 'Home_FinishButton')]//button[text()='Заказать']")
    
     # Логотип Самоката
    SCOOTER_LOGO = (By.XPATH, "//a[contains(@class, 'Header_Logo')]")
    # Логотип Яндекса
    YANDEX_LOGO = (By.XPATH, "//a[contains(@href, 'yandex')]")

class FaqLocators:
    # Шаблоны для вопросов и ответов
    QUESTION_BUTTON = "accordion__heading-{}"
    ANSWER_PANEL = "accordion__panel-{}"
    
class OrderPageLocators:
    # --- Шаг 1: Для кого самокат ---
    NAME_INPUT = (By.XPATH, "//input[@placeholder='* Имя']")
    SURNAME_INPUT = (By.XPATH, "//input[@placeholder='* Фамилия']")
    ADDRESS_INPUT = (By.XPATH, "//input[@placeholder='* Адрес: куда привезти заказ']")
    METRO_INPUT = (By.XPATH, "//input[@placeholder='* Станция метро']")
    PHONE_INPUT = (By.XPATH, "//input[@placeholder='* Телефон: на него позвонит курьер']")
    NEXT_BUTTON = (By.XPATH, "//button[text()='Далее']")

    # --- Шаг 2: Про аренду ---
    DATE_INPUT = (By.XPATH, "//input[@placeholder='* Когда привезти самокат']")
    RENTAL_PERIOD_DROPDOWN = (By.CLASS_NAME, "Dropdown-placeholder")
    RENTAL_PERIOD_OPTION = (By.XPATH, "//div[contains(@class, 'Dropdown-option') and text()='сутки']")
    COLOR_BLACK_CHECKBOX = (By.ID, "black")
    # Кнопка «Заказать» на втором шаге (ищем внутри формы)
    SUBMIT_ORDER_BUTTON = (By.XPATH, "//button[contains(@class, 'Button_Middle__1CSJM') and text()='Заказать']")

    # --- Модальные окна ---
    CONFIRM_ORDER_BUTTON = (By.XPATH, "//button[contains(text(), 'Да')]")
    ORDER_SUCCESS_MODAL = (By.XPATH, "//div[contains(text(), 'Заказ оформлен')]")
    
       