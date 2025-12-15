"""Конфигурация pytest и фикстуры."""

import os

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

from pages.login_page import LoginPage


@pytest.fixture(scope="function")
def driver() -> webdriver.Chrome:
    """
    Фикстура для создания экземпляра WebDriver.

    Yields:
        Экземпляр Chrome WebDriver
    """
    chrome_options = Options()
    chrome_options.add_argument("--headless")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--disable-gpu")
    chrome_options.add_argument("--window-size=1920,1080")

    # Попытка использовать Chromium, если Chrome недоступен
    chromium_paths = [
        "/usr/bin/chromium-browser",
        "/usr/bin/chromium",
        "/snap/bin/chromium",
    ]
    for chromium_path in chromium_paths:
        if os.path.exists(chromium_path):
            chrome_options.binary_location = chromium_path
            break

    # Указываем версию ChromeDriver напрямую, если Chrome не установлен
    def find_chromedriver(path: str) -> str:
        """Найти исполняемый файл chromedriver."""
        # Если это правильный файл chromedriver
        if os.path.isfile(path) and "chromedriver" in path and os.access(path, os.X_OK):
            if not path.endswith("THIRD_PARTY_NOTICES.chromedriver"):
                return path

        # Ищем в родительской директории
        parent_dir = os.path.dirname(path) if os.path.isfile(path) else path
        chromedriver_path = os.path.join(parent_dir, "chromedriver")
        if os.path.isfile(chromedriver_path) and os.access(chromedriver_path, os.X_OK):
            return chromedriver_path

        # Ищем в директории рекурсивно
        if os.path.isdir(path):
            for root, dirs, files in os.walk(path):
                for file in files:
                    if file == "chromedriver" and not file.endswith("NOTICES"):
                        full_path = os.path.join(root, file)
                        if os.access(full_path, os.X_OK):
                            return full_path

        # Если ничего не найдено, возвращаем путь к chromedriver в той же директории
        return chromedriver_path if os.path.exists(chromedriver_path) else path

    try:
        driver_path = ChromeDriverManager().install()
        driver_path = find_chromedriver(driver_path)
        # Устанавливаем права на выполнение
        os.chmod(driver_path, 0o755)
        service = Service(driver_path)
    except Exception as e:
        # Если не удалось определить версию, используем последнюю стабильную
        try:
            driver_path = ChromeDriverManager(driver_version="131.0.6778.85").install()
            driver_path = find_chromedriver(driver_path)
            # Устанавливаем права на выполнение
            os.chmod(driver_path, 0o755)
            service = Service(driver_path)
        except Exception:
            raise RuntimeError(
                "Не удалось установить ChromeDriver. "
                "Убедитесь, что Chrome или Chromium установлен в системе, "
                "или используйте Docker для запуска тестов."
            ) from e

    driver = webdriver.Chrome(service=service, options=chrome_options)
    driver.implicitly_wait(5)

    yield driver

    driver.quit()


@pytest.fixture(scope="function")
def login_page(driver: webdriver.Chrome) -> LoginPage:
    """
    Фикстура для создания экземпляра LoginPage.

    Args:
        driver: Экземпляр WebDriver

    Returns:
        Экземпляр LoginPage
    """
    page = LoginPage(driver)
    page.open()
    return page
