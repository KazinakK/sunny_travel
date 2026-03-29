# app/__init__.py

from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_migrate import Migrate
from app.models import db, User

# ������������� Flask-Login
login_manager = LoginManager()
login_manager.login_view = 'auth.login'  # �������, ���� �������������� ��� ���������������� �������

def create_app():
    app = Flask(__name__)
    
    # �������� ������������
    app.config.from_object('config.Config')
    
    # ������������� ����������
    db.init_app(app)
    login_manager.init_app(app)
    migrate = Migrate(app, db)

    # ������ � ����������� ����������
    from .views import main, admin, auth, tour, search
    app.register_blueprint(main.bp)
    app.register_blueprint(admin.bp)
    app.register_blueprint(search.bp)
    app.register_blueprint(tour.bp)
    app.register_blueprint(auth.bp)

    return app

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))