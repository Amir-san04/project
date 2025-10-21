from flask import Blueprint, render_template, jsonify

bp = Blueprint('about', __name__)

@bp.route('/about')
def about():
    """
    Страница О проекте
    """
    return render_template('about.html', title="О проекте")

@bp.route('/api/about')
def about_api():
    """
    API эндпоинт с информацией о проекте
    """
    return jsonify({
        "project": "Flask + MongoDB приложение",
        "version": "1.0.0",
        "developer": "Ваше Имя",
        "description": "Учебный проект с Docker Compose"
    })