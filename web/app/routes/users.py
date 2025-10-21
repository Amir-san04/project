from flask import Blueprint, render_template, jsonify
from app.database.connection import get_users_collection

bp = Blueprint('users', __name__)

@bp.route('/users')
def users():
    """
    Страница со списком пользователей
    """
    collection = get_users_collection()
    
    if collection is None:
        return render_template('users.html', users=[], error="Ошибка подключения к базе данных")
    
    users_list = []
    for user in collection.find():
        user["_id"] = str(user["_id"])
        users_list.append(user)
    
    return render_template('users.html', users=users_list, title="Пользователи")

@bp.route('/api/users', methods=['GET'])
def get_users():
    """
    API эндпоинт для получения всех пользователей
    """
    collection = get_users_collection()
    
    if collection is None:
        return jsonify({"error": "Ошибка подключения к базе данных"}), 500
    
    users_list = []
    for user in collection.find():
        user["_id"] = str(user["_id"])
        users_list.append(user)
    
    return jsonify({
        "count": len(users_list),
        "users": users_list
    })