from flask import Blueprint, request, jsonify
from app.database.connection import get_users_collection

bp = Blueprint('update', __name__)

@bp.route('/api/update', methods=['PUT', 'PATCH'])
def update_user():
    """
    API эндпоинт для обновления данных пользователя
    """
    collection = get_users_collection()
    
    if collection is None:
        return jsonify({"error": "Ошибка подключения к базе данных"}), 500
    
    data = request.get_json()
    
    if not data or 'name' not in data:
        return jsonify({"error": "Необходимо указать имя пользователя"}), 400
    
    name = data.get("name")
    update_data = {}
    
    if 'age' in data:
        update_data['age'] = data['age']
    if 'email' in data:
        update_data['email'] = data['email']
    
    if not update_data:
        return jsonify({"error": "Нет данных для обновления"}), 400
    
    try:
        result = collection.update_one(
            {"name": name},
            {"$set": update_data}
        )
        
        if result.matched_count > 0:
            return jsonify({
                "message": f"Данные пользователя '{name}' успешно обновлены",
                "modified": result.modified_count
            }), 200
        else:
            return jsonify({
                "message": f"Пользователь '{name}' не найден"
            }), 404
    except Exception as e:
        return jsonify({"error": str(e)}), 500