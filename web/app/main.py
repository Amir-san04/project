from flask import Flask, render_template
from routes import home, about, users, create, delete, update  # ✅

app = Flask(__name__)

# Регистрация маршрутов
app.register_blueprint(home.bp)
app.register_blueprint(about.bp)
app.register_blueprint(users.bp)
app.register_blueprint(create.bp)
app.register_blueprint(delete.bp)
app.register_blueprint(update.bp)

if __name__ == '__main__':
    print("🚀 Запуск Flask приложения на http://0.0.0.0:8000")
    app.run(host="0.0.0.0", port=8000, debug=True)