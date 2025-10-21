from flask import Blueprint, request, jsonify, redirect, url_for, flash
from app.database.connection import get_users_collection

bp = Blueprint('create', __name__)

@bp.route('/api/create', methods=['POST'])
def create_user():
    """
    API эндпоинт для создания пользователя
    """
    collection = get_users_collection()
    
    if collection is None:
        return jsonify({"error": "Ошибка подключения к базе данных"}), 500
    
    data = request.get_json()
    
    if not data or 'name' not in data:
        return jsonify({"error": "Необходимо указать имя пользователя"}), 400
    
    user = {
        "name": data.get("name"),
        "age": data.get("age", 0),
        "email": data.get("email", "")
    }
    
    try:
        result = collection.insert_one(user)
        return jsonify({
            "message": "Пользователь успешно создан",
            "id": str(result.inserted_id)
        }), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@bp.route('/create', methods=['POST'])
def create_user_form():
    """
    Обработка формы создания пользователя
    """
    collection = get_users_collection()
    
    if collection is None:
        return redirect(url_for('users.users'))
    
    name = request.form.get('name')
    age = request.form.get('age', 0)
    email = request.form.get('email', '')
    
    if name:
        user = {
            "name": name,
            "age": int(age) if age else 0,
            "email": email
        }
        collection.insert_one(user)
    
    return redirect(url_for('users.users'))