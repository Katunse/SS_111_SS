from flask import Flask, request, render_template
from flask_sqlalchemy import SQLAlchemy

# Создаем приложение Flask
app = Flask(__name__)

# Настраиваем базу данных SQLite
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///data.db'
db = SQLAlchemy(app)

# Создаем модель пользователя
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(120))

# Создаем таблицы при первом запросе
@app.before_first_request
def create_tables():
    db.create_all()

# Обработчик маршрутов
@app.route('/', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        email = request.form['email']
        password = request.form['password']

        # Проверяем, есть ли уже такой пользователь или почта
        existing_username = User.query.filter_by(username=username).first()
        existing_email = User.query.filter_by(email=email).first()

        if existing_username or existing_email:
            error_message = "Имя пользователя или почта уже заняты"
            return render_template('register.html', error=error_message)
        else:
            # Создаем нового пользователя
            new_user = User(username=username, email=email, password=password)
            db.session.add(new_user)
            db.session.commit()
            return "<h1>Регистрация прошла успешно!</h1>"
    return render_template('register.html')

# Запускаем приложение
if __name__ == '__main__':
    app.run(debug=True)