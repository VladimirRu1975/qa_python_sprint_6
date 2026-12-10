import allure
import pytest
from pages.main_page import MainPage
from pages.order_page import OrderPage
from locators import MainPageLocators

@allure.feature("Заказ самоката")
class TestOrder:

    @allure.title("Позитивный сценарий заказа через {button_name} кнопку 'Заказать'")
    @pytest.mark.parametrize("order_button_locator, button_name, name, surname, address, metro, phone, date", [
        # Первый набор данных (верхняя кнопка)
        (MainPageLocators.ORDER_BUTTON_TOP, "верхнюю", "Иван", "Иванов", "ул. Ленина, 1", "Речной вокзал", "+79998887766", "01.01.2024"),
        # Второй набор данных (нижняя кнопка)
        (MainPageLocators.ORDER_BUTTON_BOTTOM, "нижнюю", "Петр", "Петров", "ул. Пушкина, 2", "Сокольники", "+79997776655", "02.02.2024")
    ])
    def test_order_scooter(self, driver, order_button_locator, button_name, name, surname, address, metro, phone, date):
        main_page = MainPage(driver)
        order_page = OrderPage(driver)

        # 1. Нажимаем на кнопку Заказать (без if!)
        with allure.step(f"Нажимаем {button_name} кнопку 'Заказать'"):
            main_page.click_via_js(order_button_locator)

        # 2. Заполняем первый шаг (Имя, Фамилия, Адрес, Метро, Телефон)
        order_page.fill_first_step(name, surname, address, metro, phone)

        # 3. Заполняем второй шаг (Дата, Срок аренды, Цвет)
        order_page.fill_date(date)
        order_page.choose_rental_period()
        order_page.choose_color()
        
        # 4. Нажимаем "Заказать"
        order_page.click_submit_order()

        # 5. Подтверждаем заказ в модальном окне (кнопка "Да")
        order_page.click_confirm_order()

        # 6. Проверяем, что появилось окно "Заказ оформлен"
        assert order_page.is_order_success_visible()
        
        