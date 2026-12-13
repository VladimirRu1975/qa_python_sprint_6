import allure
import pytest
from pages.main_page import MainPage
from pages.order_page import OrderPage
from test_data import ORDER_DATA

@allure.epic("UI-тестирование")
@allure.feature("Заказ самоката")
class TestOrder:

    @allure.title("Позитивный сценарий заказа через {data[button_name]} кнопку 'Заказать'")
    @pytest.mark.parametrize("data", ORDER_DATA)
    def test_order_scooter(self, driver, data):
        main_page = MainPage(driver)
        order_page = OrderPage(driver)

        # Динамически вызываем метод из данных
        button_action = getattr(main_page, data["button_method"])
        
        with allure.step(f"Нажимаем кнопку 'Заказать'"):
            button_action()

        order_page.fill_first_step(
            name=data["name"],
            surname=data["surname"],
            address=data["address"],
            metro=data["metro"],
            phone=data["phone"]
        )
        order_page.fill_date(data["date"])
        order_page.choose_rental_period()
        order_page.choose_color()
        order_page.click_submit_order()
        order_page.click_confirm_order()
        assert order_page.is_order_success_visible()
        
        