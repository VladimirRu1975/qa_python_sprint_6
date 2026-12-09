import allure
import pytest
from pages.main_page import MainPage
from pages.order_page import OrderPage

@allure.feature("Заказ самоката")
class TestOrder:

    @allure.title("Позитивный сценарий заказа через кнопку '{button_type}'")
    @pytest.mark.parametrize("button_type, name, surname, address, metro, phone, date", [
        ("top", "Иван", "Иванов", "ул. Ленина, 1", "Речной вокзал", "+79998887766", "01.01.2024"),
        ("bottom", "Петр", "Петров", "ул. Пушкина, 2", "Сокольники", "+79997776655", "02.02.2024")
    ])
    def test_order_scooter(self, driver, button_type, name, surname, address, metro, phone, date):
        main_page = MainPage(driver)
        order_page = OrderPage(driver)

        # 1. Нажимаем на кнопку Заказать
        with allure.step(f"Нажимаем кнопку 'Заказать' ({button_type})"):
            if button_type == "top":
                main_page.click_order_button_top()
            else:
                main_page.click_order_button_bottom()

        # 2. Заполняем первый шаг
        order_page.fill_first_step(name, surname, address, metro, phone)

        # 3. Заполняем второй шаг
        order_page.fill_date(date)
        order_page.choose_rental_period()
        order_page.choose_color()
        order_page.click_submit_order()

        # 4. Подтверждаем заказ
        order_page.click_confirm_order()

        # 5. Проверяем, что заказ оформлен
        assert order_page.is_order_success_visible()
        
        