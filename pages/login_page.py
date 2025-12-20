"""Page Object для страницы логина."""

from typing import Optional

from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class LoginPage:
    """Класс для работы со страницей авторизации."""

    def __init__(self, driver: WebDriver, timeout: int = 10) -> None:
        """
        Инициализация страницы логина.

        Args:
            driver: Экземпляр WebDriver
            timeout: Таймаут для ожидания элементов (секунды)
        """
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)
        self.url = "https://www.saucedemo.com/"

        # Локаторы
        self.username_input = (By.ID, "user-name")
        self.password_input = (By.ID, "password")
        self.login_button = (By.ID, "login-button")
        self.error_message = (By.CSS_SELECTOR, "[data-test='error']")
        self.inventory_container = (By.ID, "inventory_container")

    def open(self) -> None:
        """Открыть страницу логина."""
        self.driver.get(self.url)

    def enter_username(self, username: str) -> None:
        """
        Ввести имя пользователя.

        Args:
            username: Имя пользователя
        """
        element = self.wait.until(EC.presence_of_element_located(self.username_input))
        element.clear()
        element.send_keys(username)

    def enter_password(self, password: str) -> None:
        """
        Ввести пароль.

        Args:
            password: Пароль
        """
        element = self.wait.until(EC.presence_of_element_located(self.password_input))
        element.clear()
        element.send_keys(password)

    def click_login_button(self) -> None:
        """Нажать кнопку входа."""
        element = self.wait.until(EC.element_to_be_clickable(self.login_button))
        element.click()

    def login(self, username: str, password: str) -> None:
        """
        Выполнить полный процесс логина.

        Args:
            username: Имя пользователя
            password: Пароль
        """
        self.enter_username(username)
        self.enter_password(password)
        self.click_login_button()

    def get_error_message(self) -> Optional[str]:
        """
        Получить текст сообщения об ошибке.

        Returns:
            Текст ошибки или None, если ошибка не отображается
        """
        try:
            element = self.wait.until(
                EC.presence_of_element_located(self.error_message)
            )
            return element.text
        except Exception:
            return None

    def is_error_displayed(self) -> bool:
        """
        Проверить, отображается ли сообщение об ошибке.

        Returns:
            True, если ошибка отображается, иначе False
        """
        return self.get_error_message() is not None

    def is_inventory_page_loaded(self) -> bool:
        """
        Проверить, загружена ли страница каталога товаров.

        Returns:
            True, если страница загружена, иначе False
        """
        try:
            self.wait.until(EC.presence_of_element_located(self.inventory_container))
            return True
        except Exception:
            return False

    def wait_for_inventory_page(self, timeout: int = 30) -> None:
        """
        Дождаться загрузки страницы каталога товаров.

        Args:
            timeout: Таймаут ожидания в секундах (по умолчанию 30)
        """
        wait = WebDriverWait(self.driver, timeout)
        wait.until(EC.presence_of_element_located(self.inventory_container))

    def get_current_url(self) -> str:
        """
        Получить текущий URL.

        Returns:
            Текущий URL страницы
        """
        return self.driver.current_url
