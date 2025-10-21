FROM python:3.11-slim

# Рабочая директория - родительская для app
WORKDIR /code

# Копируем зависимости
COPY requirements.txt .

# Устанавливаем зависимости
RUN pip install --no-cache-dir -r requirements.txt

# Копируем app как подпапку
COPY app/ ./app

# Добавляем /code в PYTHONPATH (чтобы Python нашел модуль app)
ENV PYTHONPATH=/code

# Запускаем приложение
CMD ["python", "app/main.py"]