FROM python:3.10-slim

# Установка зависимостей системы
RUN apt-get update && apt-get install -y \
    wget \
    gnupg \
    unzip \
    curl \
    ca-certificates \
    openjdk-21-jre-headless \
    && rm -rf /var/lib/apt/lists/*

# Установка Chrome
RUN wget -q -O - https://dl-ssl.google.com/linux/linux_signing_key.pub | gpg --dearmor -o /usr/share/keyrings/googlechrome-linux-keyring.gpg \
    && echo "deb [arch=amd64 signed-by=/usr/share/keyrings/googlechrome-linux-keyring.gpg] http://dl.google.com/linux/chrome/deb/ stable main" >> /etc/apt/sources.list.d/google.list \
    && apt-get update \
    && apt-get install -y google-chrome-stable \
    && rm -rf /var/lib/apt/lists/*

# Установка рабочей директории
WORKDIR /app

# Копирование файлов зависимостей
COPY requirements.txt .

# Установка Python зависимостей
RUN pip install --no-cache-dir -r requirements.txt

# Копирование кода проекта
COPY . .

# Установка Allure
RUN wget https://github.com/allure-framework/allure2/releases/download/2.24.1/allure-2.24.1.tgz \
    && tar -zxf allure-2.24.1.tgz -C /opt/ \
    && rm allure-2.24.1.tgz \
    && ln -s /opt/allure-2.24.1/bin/allure /usr/local/bin/allure

# Команда по умолчанию: запуск тестов и генерация отчета
CMD ["/bin/sh", "-c", "pytest tests/ -v --alluredir=allure-results && allure generate allure-results -o allure-report --clean && echo 'Allure отчет сгенерирован в директории allure-report/'"]

