# Автоматизация тестирования авторизации на saucedemo.com

Проект для автоматизации тестирования функционала авторизации на сайте https://www.saucedemo.com/

## Технологии

- Python 3.10
- Selenium WebDriver
- pytest
- Allure Reports
- Docker

## Структура проекта

```
effective_mobile_test/
├── pages/              # Page Object модели
│   ├── __init__.py
│   └── login_page.py
├── tests/              # Тесты
│   ├── __init__.py
│   └── test_login.py
├── conftest.py         # Конфигурация pytest и фикстуры
├── requirements.txt    # Зависимости Python
├── pytest.ini         # Конфигурация pytest
├── Dockerfile         # Docker образ для запуска тестов
└── README.md          # Документация
```

## Тесты

Проект содержит 5 тестов для проверки различных сценариев авторизации:

1. **test_successful_login** - Успешный логин (standard_user / secret_sauce)
2. **test_login_with_wrong_password** - Логин с неверным паролем
3. **test_login_locked_out_user** - Логин заблокированного пользователя (locked_out_user)
4. **test_login_with_empty_fields** - Логин с пустыми полями
5. **test_login_performance_glitch_user** - Логин пользователем performance_glitch_user

## Установка и запуск

### Локальный запуск

1. Установите зависимости:
```bash
pip install -r requirements.txt
```

2. Установите ChromeDriver:
   - Скачайте ChromeDriver с https://chromedriver.chromium.org/
   - Добавьте его в PATH или используйте webdriver-manager (уже включен в зависимости)

3. Запустите тесты:
```bash
pytest tests/ -v
```

4. Генерация Allure отчета:
```bash
# Установите Allure (если еще не установлен)
# Для Linux/Mac:
# sudo apt-get install allure  # или brew install allure

# Генерация отчета
allure serve allure-results
```

### Запуск в Docker

1. Соберите Docker образ:
```bash
docker build -t saucedemo-tests .
```

2. Запустите тесты в контейнере:
```bash
docker run --rm saucedemo-tests
```

3. Для получения Allure результатов:
```bash
docker run --rm -v $(pwd)/allure-results:/app/allure-results saucedemo-tests
```

## Требования

- Python 3.10
- Chrome браузер
- ChromeDriver (совместимый с версией Chrome)

## Особенности реализации

- Использован паттерн Page Object для удобства поддержки
- Все тесты используют Allure для детальных отчетов
- Тесты проверяют корректность URL и наличие элементов на странице
- Поддержка headless режима для CI/CD
- Docker образ включает все необходимые зависимости

