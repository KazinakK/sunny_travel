# config.py

import os

class Config:
    SECRET_KEY = os.getenv('SECRET_KEY', 'dev_secret_key')  # Защита форм и сессий
    SQLALCHEMY_DATABASE_URI = os.getenv('DATABASE_URL', 'sqlite:///sunnytravel.db')  # SQLite по умолчанию
    SQLALCHEMY_TRACK_MODIFICATIONS = False  # Отключение уведомлений SQLAlchemy

from dotenv import load_dotenv
load_dotenv()
