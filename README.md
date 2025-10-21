# 🚀 Flask + MongoDB приложение в Docker

Учебный проект для демонстрации работы Flask с MongoDB в контейнерной среде.

## 📦 Технологии

- **Python 3.11**
- **Flask 3.0**
- **MongoDB latest**
- **Docker & Docker Compose**
- **PyMongo**

## 🏗️ Структура проекта
```
project/
├── docker-compose.yml
├── README.md
├── web/
│   ├── Dockerfile
│   ├── requirements.txt
│   └── app/
│       ├── main.py
│       ├── database/
│       ├── routes/
│       └── templates/
└── mongo/
    └── data/
```

## 🚀 Запуск проекта

1. Убедитесь, что установлены Docker и Docker Compose

2. Склонируйте репозиторий и перейдите в папку проекта

3. Запустите проект:
```bash
docker compose up --build
```

4. Откройте браузер и перейдите по адресу:
```
http://localhost:8000
```

## 🔗 Доступные маршруты

### Web интерфейс:
- `GET /` - Главная страница
- `GET /about` - О проекте
- `GET /users` - Список пользователей
- `POST /create` - Создание пользователя (форма)

### API эндпоинты:
- `GET /api/users` - Получить всех пользователей
- `GET /api/about` - Информация о проекте
- `POST /api/create` - Создать пользователя
- `PUT /api/update` - Обновить пользователя
- `DELETE /api/delete` - Удалить пользователя

## 📝 Примеры использования API

### Создание пользователя:
```bash
curl -X POST http://localhost:8000/api/create \
  -H "Content-Type: application/json" \
  -d '{"name": "Иван", "age": 25, "email": "ivan@mail.com"}'
```

### Получение всех пользователей:
```bash
curl http://localhost:8000/api/users
```

### Обновление пользователя:
```bash
curl -X PUT http://localhost:8000/api/update \
  -H "Content-Type: application/json" \
  -d '{"name": "Иван", "age": 26}'
```

### Удаление пользователя:
```bash
curl -X DELETE http://localhost:8000/api/delete \
  -H "Content-Type: application/json" \
  -d '{"name": "Иван"}'
```

## 🛑 Остановка проекта
```bash
docker compose down
```

Для полного удаления данных:
```bash
docker compose down -v
```

## 📚 Подключение к MongoDB

Внутри контейнера:
```
mongodb://admin:adminpass@mongo:27017/
```

С хоста (для отладки):
```
mongodb://admin:adminpass@localhost:27017/
```

## 👨‍💻 Автор

Ваше Имя - 2025