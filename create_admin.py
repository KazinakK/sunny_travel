"""
Скрипт создания администратора
Запуск: python create_admin.py
"""
import sqlite3
from werkzeug.security import generate_password_hash
from datetime import datetime

# Настройки админа
USERNAME = input("Введите имя администратора: ")
EMAIL = input("Введите email администратора: ")
PASSWORD = input("Введите пароль администратора: ")

# Хеширование пароля
hashed_password = generate_password_hash(PASSWORD)

# Подключение к БД
conn = sqlite3.connect('instance/sunnytravel.db')
cursor = conn.cursor()

try:
    # Проверка, существует ли уже пользователь с таким email
    cursor.execute("SELECT id FROM user WHERE email = ?", (EMAIL,))
    existing = cursor.fetchone()
    
    if existing:
        print(f"\nПользователь с email {EMAIL} уже существует!")
        # Обновляем роль и пароль
        cursor.execute("""
            UPDATE user 
            SET role = 'admin', password = ? 
            WHERE email = ?
        """, (hashed_password, EMAIL))
        print(f"Пользователю {EMAIL} установлена роль 'admin' и новый пароль.")
    else:
        # Создаём нового админа
        cursor.execute("""
            INSERT INTO user (username, email, password, role, created_at)
            VALUES (?, ?, ?, 'admin', ?)
        """, (USERNAME, EMAIL, hashed_password, datetime.now()))
        print(f"\nАдминистратор {USERNAME} успешно создан!")
    
    conn.commit()
    
    print("\n" + "=" * 50)
    print("Данные для входа:")
    print(f"  Email: {EMAIL}")
    print(f"  Пароль: {PASSWORD}")
    print("=" * 50)
    
except Exception as e:
    print(f"Ошибка: {e}")
    conn.rollback()
finally:
    conn.close()
