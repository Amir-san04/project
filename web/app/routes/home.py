from flask import Blueprint, render_template

bp = Blueprint('home', __name__)

@bp.route('/')
def index():
    """
    Главная страница приложения
    """
    return render_template('index.html', title="Главная")