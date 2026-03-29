from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import Column, Integer, String, Boolean
from flask_login import UserMixin
from datetime import datetime
from flask_wtf import FlaskForm
from wtforms import StringField, DecimalField, TextAreaField, BooleanField, DateField, SelectField
from wtforms.validators import DataRequired

# Создаем объект SQLAlchemy, который будет использоваться для всех моделей
db = SQLAlchemy()

# Ассоциированная таблица для связи "многие ко многим" между турами и пользователями (если нужно будет)
user_bookings = db.Table('user_bookings',
    db.Column('user_id', db.Integer, db.ForeignKey('user.id')),
    db.Column('tour_id', db.Integer, db.ForeignKey('tour.id'))
)

# Модель пользователя (клиент или администратор)
class User(UserMixin, db.Model):
    __tablename__ = 'user'
    
    id = db.Column(db.Integer, primary_key=True)  # Уникальный ID пользователя
    username = db.Column(db.String(64), unique=True, nullable=False)  # Имя пользователя
    email = db.Column(db.String(120), unique=True, nullable=False)  # Email для входа
    password = db.Column(db.String(128), nullable=False)  # Захешированный пароль
    is_admin = db.Column(db.Boolean, default=False)  # Флаг: является ли пользователь администратором
    role = db.Column(db.String(20), default='user')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    # Отношение: пользователь может оставлять много отзывов
    reviews = db.relationship('Review', backref='user', lazy=True)
    # Отношение: пользователь может делать бронирования
    bookings = db.relationship('Booking', backref='user', lazy=True)

    def __repr__(self):
        return f'<User {self.username}>'

    @property
    def is_admin(self):
        return self.role == 'admin'

    @property
    def is_manager(self):
        return self.role == 'manager'

# Модель туристической путевки
class Tour(db.Model):
    __tablename__ = 'tour'

    id = db.Column(db.Integer, primary_key=True)  # Уникальный ID тура
    title = db.Column(db.String(100), nullable=False)  # Название тура
    description = db.Column(db.Text, nullable=False)  # Подробное описание
    country = db.Column(db.String(50), nullable=False)  # Страна
    city = db.Column(db.String(50), nullable=True)  # Город (опционально)
    price = db.Column(db.Float, nullable=False)  # Цена тура
    start_date = db.Column(db.Date, nullable=False)  # Дата начала тура
    end_date = db.Column(db.Date, nullable=False)  # Дата окончания тура
    available_slots = db.Column(db.Integer, nullable=False)  # Кол-во доступных мест
    is_hot = db.Column(db.Boolean, default=False)  # Является ли тур "горящим"
    tour_type = db.Column(db.String(20), default='tourist')  # Тип тура: cruise, resort, tourist, business, exclusive
    images = db.Column(db.Text)


    # Отношение: тур может иметь несколько бронирований
    bookings = db.relationship(
    'Booking',
    backref='tour',
    cascade='all, delete-orphan',
    passive_deletes=True
    )

    # Отношение: тур может иметь много отзывов
    reviews = db.relationship('Review', backref='tour', lazy=True)

    def __repr__(self):
        return f'<Tour {self.title}>'

# Модель редактора туров
class TourForm(FlaskForm):
    name = StringField('Название', validators=[DataRequired()])
    country = StringField('Страна', validators=[DataRequired()])
    city = StringField('Город', validators=[DataRequired()])
    price = DecimalField('Цена', validators=[DataRequired()])
    description = TextAreaField('Описание', validators=[DataRequired()])
    start_date = DateField('Дата начала', validators=[DataRequired()])
    end_date = DateField('Дата окончания', validators=[DataRequired()])
    is_hot = BooleanField('Горящий тур')
    tour_type = SelectField('Тип тура', choices=[
        ('cruise', 'Круизный'),
        ('resort', 'Курортный'),
        ('tourist', 'Туристический'),
        ('business', 'Бизнес'),
        ('exclusive', 'Эксклюзивный')
    ], default='tourist')

# Модель бронирования тура
class Booking(db.Model):
    __tablename__ = 'booking'
    
    id = db.Column(db.Integer, primary_key=True)  # Уникальный ID бронирования
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)  # Внешний ключ к пользователю
    tour_id = db.Column( # Внешний ключ к туру
    db.Integer,
    db.ForeignKey('tour.id', ondelete='CASCADE', name='fk_booking_tour_id'),
    nullable=False
    )  
    number_of_people = db.Column(db.Integer, nullable=False)  # Кол-во человек
    booked_at = db.Column(db.DateTime, default=datetime.utcnow)  # Дата и время бронирования

    def __repr__(self):
        return f'<Booking by User {self.user_id} for Tour {self.tour_id}>'

# Модель отзыва
class Review(db.Model):
    __tablename__ = 'review'
    
    id = db.Column(db.Integer, primary_key=True)  # Уникальный ID отзыва
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)  # Автор отзыва
    tour_id = db.Column(db.Integer, db.ForeignKey('tour.id'), nullable=False)  # Тур, к которому оставлен отзыв
    rating = db.Column(db.Integer, nullable=False)  # Оценка (например, от 1 до 5)
    comment = db.Column(db.Text, nullable=True)  # Текст отзыва
    created_at = db.Column(db.DateTime, default=datetime.utcnow)  # Дата создания

    def __repr__(self):
        return f'<Review by User {self.user_id} for Tour {self.tour_id}>'
