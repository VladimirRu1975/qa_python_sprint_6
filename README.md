# Sprint 6 - Автотесты для сервиса Яндекс.Самокат

Проект содержит UI-автотесты для учебного сервиса «Яндекс.Самокат».
Тесты написаны с использованием паттерна Page Object Model.

## Технологии:
- Python 3
- Selenium WebDriver (тесты запускаются в браузере **Mozilla Firefox**)
- Pytest
- Allure (для отчетов)

## Структура проекта:
- `pages/` — Page Object классы страниц.
- `tests/` — файлы с тестами (разделены по функциональности).
- `locators.py` — файл со всеми локаторами.
- `conftest.py` — фикстуры (настройка драйвера).

## Установка и запуск:
1. Клонируйте репозиторий.
2. Создайте виртуальное окружение: `python -m venv .venv`
3. Активируйте его: `source .venv/Scripts/activate` (для Windows).
4. Установите зависимости: `pip install -r requirements.txt`
5. Запустите тесты: `pytest tests/ -v`

## Allure-отчет:
Для генерации отчета выполните: `pytest tests/ --alluredir=allure_results`