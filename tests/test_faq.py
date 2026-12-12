import allure
import pytest
from pages.main_page import MainPage
from test_data import FAQ_EXPECTED_TEXTS

@allure.epic("UI-тестирование")
@allure.feature("FAQ")
class TestFaq:
    @allure.title("Проверка вопроса №{index}")
    @pytest.mark.parametrize("index", range(len(FAQ_EXPECTED_TEXTS)))
    def test_faq_answers(self, driver, index):
        main_page = MainPage(driver)
        main_page.click_faq_question(index)
        actual_text = main_page.get_faq_answer_text(index)
        assert actual_text == FAQ_EXPECTED_TEXTS[index]
        
        