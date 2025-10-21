from pymongo import MongoClient
import os
import socket


def is_docker_environment() -> bool:
    """
    Проверяет, запущено ли приложение внутри Docker-контейнера.
    Определяется по наличию файла /.dockerenv или хоста mongo в сети.
    """
    if os.path.exists("/.dockerenv"):
        return True
    try:
        socket.gethostbyname("mongo")
        return True
    except socket.error:
        return False


def get_db():
    """
    Подключение к MongoDB — автоматически определяет среду (Docker или локально).
    """
    if is_docker_environment():
        mongo_url = "mongodb://admin:adminpass@mongo:27017/"
    else:
        mongo_url = os.getenv("MONGO_URL", "mongodb://localhost:27017/")

    try:
        client = MongoClient(mongo_url, serverSelectionTimeoutMS=5000)
        client.admin.command("ping")
        print(f"✅ Успешное подключение к MongoDB по адресу: {mongo_url}")
        db = client["mydatabase"]
        return db
    except Exception as e:
        print(f"❌ Ошибка подключения к MongoDB ({mongo_url}): {e}")
        return None


def get_users_collection():
    """
    Возвращает коллекцию 'users' из базы данных.
    """
    db = get_db()
    if db is not None:
        return db["users"]
    return None
