from flask import Blueprint, request, jsonify
from app.database.connection import get_users_collection

bp = Blueprint('delete', __name__)

@bp.route('/api/delete', methods=['POST', 'DELETE'])
def delete_user():
    """
    API эндпоинт для удаления пользователя
    """
    collection = get_users_collection()
    
    if collection is None:
        return jsonify({"error": "Ошибка подключения к базе данных"}), 500
    
    data = request.get_json()
    
    if not data or 'name' not in data:
        return jsonify({"error": "Необходимо указать имя пользователя"}), 400
    
    name = data.get("name")
    
    try:
        result = collection.delete_one({"name": name})
        
        if result.deleted_count > 0:
            return jsonify({
                "message": f"Пользователь '{name}' успешно удалён"
            }), 200
        else:
            return jsonify({
                "message": f"Пользователь '{name}' не найден"
            }), 404
    except Exception as e:
        return jsonify({"error": str(e)}), 500