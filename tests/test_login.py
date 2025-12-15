"""Тесты для проверки авторизации на сайте saucedemo.com."""

import allure
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from pages.login_page import LoginPage


@allure.feature("Авторизация")
@allure.story("Успешный логин")
def test_successful_login(login_page: LoginPage) -> None:
    """Тест успешной авторизации с валидными данными."""
    with allure.step("Ввести валидные учетные данные"):
        login_page.login("standard_user", "secret_sauce")

    with allure.step("Проверить переход на страницу каталога"):
        assert login_page.is_inventory_page_loaded(), "Страница каталога не загружена"

    with allure.step("Проверить URL страницы"):
        current_url = login_page.get_current_url()
        assert "inventory.html" in current_url, f"Неверный URL: {current_url}"

    with allure.step("Проверить отсутствие ошибок"):
        assert (
            not login_page.is_error_displayed()
        ), "Отображается ошибка при успешном логине"


@allure.feature("Авторизация")
@allure.story("Логин с неверным паролем")
def test_login_with_wrong_password(login_page: LoginPage) -> None:
    """Тест авторизации с неверным паролем."""
    with allure.step("Ввести валидное имя пользователя и неверный пароль"):
        login_page.login("standard_user", "wrong_password")

    with allure.step("Проверить, что остались на странице логина"):
        current_url = login_page.get_current_url()
        assert "saucedemo.com" in current_url, "Произошел переход на другую страницу"
        assert "inventory" not in current_url, "Произошел переход на страницу каталога"

    with allure.step("Проверить отображение сообщения об ошибке"):
        assert login_page.is_error_displayed(), "Сообщение об ошибке не отображается"

    with allure.step("Проверить текст ошибки"):
        error_text = login_page.get_error_message()
        assert error_text is not None, "Текст ошибки отсутствует"
        assert (
            "Username and password do not match" in error_text
            or "Epic sadface" in error_text
        )


@allure.feature("Авторизация")
@allure.story("Логин заблокированного пользователя")
def test_login_locked_out_user(login_page: LoginPage) -> None:
    """Тест авторизации заблокированного пользователя."""
    with allure.step("Ввести учетные данные заблокированного пользователя"):
        login_page.login("locked_out_user", "secret_sauce")

    with allure.step("Проверить, что остались на странице логина"):
        current_url = login_page.get_current_url()
        assert "saucedemo.com" in current_url, "Произошел переход на другую страницу"
        assert "inventory" not in current_url, "Произошел переход на страницу каталога"

    with allure.step("Проверить отображение сообщения об ошибке"):
        assert login_page.is_error_displayed(), "Сообщение об ошибке не отображается"

    with allure.step("Проверить текст ошибки о блокировке"):
        error_text = login_page.get_error_message()
        assert error_text is not None, "Текст ошибки отсутствует"
        assert "locked out" in error_text.lower() or "Epic sadface" in error_text


@allure.feature("Авторизация")
@allure.story("Логин с пустыми полями")
def test_login_with_empty_fields(login_page: LoginPage) -> None:
    """Тест авторизации с пустыми полями."""
    with allure.step("Нажать кнопку входа без заполнения полей"):
        login_page.click_login_button()

    with allure.step("Проверить, что остались на странице логина"):
        current_url = login_page.get_current_url()
        assert "saucedemo.com" in current_url, "Произошел переход на другую страницу"
        assert "inventory" not in current_url, "Произошел переход на страницу каталога"

    with allure.step("Проверить отображение сообщения об ошибке"):
        assert login_page.is_error_displayed(), "Сообщение об ошибке не отображается"

    with allure.step("Проверить текст ошибки о пустых полях"):
        error_text = login_page.get_error_message()
        assert error_text is not None, "Текст ошибки отсутствует"
        assert "Username is required" in error_text or "Epic sadface" in error_text


@allure.feature("Авторизация")
@allure.story("Логин пользователем performance_glitch_user")
def test_login_performance_glitch_user(login_page: LoginPage) -> None:
    """Тест авторизации пользователя с возможными задержками."""
    with allure.step("Ввести учетные данные performance_glitch_user"):
        login_page.login("performance_glitch_user", "secret_sauce")

    with allure.step(
        "Проверить переход на страницу каталога (с учетом возможных задержек)"
    ):
        # Увеличиваем таймаут для этого теста, так как могут быть задержки
        wait = WebDriverWait(login_page.driver, timeout=30)
        wait.until(EC.presence_of_element_located(login_page.inventory_container))

    with allure.step("Проверить URL страницы"):
        current_url = login_page.get_current_url()
        assert "inventory.html" in current_url, f"Неверный URL: {current_url}"

    with allure.step("Проверить отсутствие ошибок"):
        assert (
            not login_page.is_error_displayed()
        ), "Отображается ошибка при успешном логине"

    with allure.step("Проверить наличие элементов на странице каталога"):
        assert (
            login_page.is_inventory_page_loaded()
        ), "Элементы каталога не отображаются"
