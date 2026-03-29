import sqlite3
from werkzeug.security import generate_password_hash

conn = sqlite3.connect('instance/sunnytravel.db')
cursor = conn.cursor()

# Устанавливаем новый пароль для админа: admin123
new_password = generate_password_hash('admin123')
cursor.execute("UPDATE user SET password = ? WHERE email = 'admin@yandex.ru'", (new_password,))
conn.commit()

print("Пароль админа установлен на: admin123")
print()
print("Теперь вы можете войти:")
print("  Email: admin@yandex.ru")
print("  Пароль: admin123")

conn.close()
