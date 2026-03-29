import pytest
import sys
import os

# Добавляем корень проекта в путь
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app import create_app
from app.models import db, User, Tour, Booking, Review
from datetime import datetime, timedelta


@pytest.fixture
def app():
    """Создание тестового приложения Flask"""
    app = create_app()
    app.config['TESTING'] = True
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
    app.config['WTF_CSRF_ENABLED'] = False
    app.config['SECRET_KEY'] = 'test_secret_key'
    
    with app.app_context():
        db.create_all()
        yield app
        db.session.remove()
        db.drop_all()


@pytest.fixture
def client(app):
    """Тестовый клиент"""
    return app.test_client()


class TestUserModel:
    """Тесты модели пользователя"""
    
    def test_create_user(self, app):
        """Тест создания пользователя"""
        with app.app_context():
            user = User(username='testuser', email='test@example.com', password='hashed_password')
            db.session.add(user)
            db.session.commit()
            
            found_user = User.query.filter_by(email='test@example.com').first()
            assert found_user is not None
            assert found_user.username == 'testuser'
            assert found_user.email == 'test@example.com'
    
    def test_user_repr(self, app):
        """Тест строкового представления пользователя"""
        with app.app_context():
            user = User(username='testuser', email='test@example.com', password='hashed_password')
            db.session.add(user)
            db.session.commit()
            
            assert repr(user) == '<User testuser>'
    
    def test_user_default_role(self, app):
        """Тест роли пользователя по умолчанию"""
        with app.app_context():
            user = User(username='testuser', email='test@example.com', password='hashed_password')
            db.session.add(user)
            db.session.commit()
            
            assert user.role == 'user'
            assert not user.is_admin


class TestTourModel:
    """Тесты модели тура"""
    
    def test_create_tour(self, app):
        """Тест создания тура"""
        with app.app_context():
            tour = Tour(
                title='Test Tour',
                description='Test Description',
                country='Russia',
                city='Moscow',
                price=50000.0,
                start_date=datetime.now().date(),
                end_date=(datetime.now() + timedelta(days=7)).date(),
                available_slots=10,
                is_hot=False,
                tour_type='tourist'
            )
            db.session.add(tour)
            db.session.commit()
            
            found_tour = Tour.query.filter_by(title='Test Tour').first()
            assert found_tour is not None
            assert found_tour.country == 'Russia'
            assert found_tour.price == 50000.0
    
    def test_tour_repr(self, app):
        """Тест строкового представления тура"""
        with app.app_context():
            tour = Tour(
                title='Test Tour',
                description='Test Description',
                country='Russia',
                city='Moscow',
                price=50000.0,
                start_date=datetime.now().date(),
                end_date=(datetime.now() + timedelta(days=7)).date(),
                available_slots=10
            )
            db.session.add(tour)
            db.session.commit()
            
            assert repr(tour) == '<Tour Test Tour>'
    
    def test_tour_default_type(self, app):
        """Тест типа тура по умолчанию"""
        with app.app_context():
            tour = Tour(
                title='Test Tour',
                description='Test Description',
                country='Russia',
                city='Moscow',
                price=50000.0,
                start_date=datetime.now().date(),
                end_date=(datetime.now() + timedelta(days=7)).date(),
                available_slots=10
            )
            db.session.add(tour)
            db.session.commit()
            
            assert tour.tour_type == 'tourist'
    
    def test_hot_tour(self, app):
        """Тест горящего тура"""
        with app.app_context():
            tour = Tour(
                title='Hot Tour',
                description='Test Description',
                country='Egypt',
                city='Hurghada',
                price=30000.0,
                start_date=datetime.now().date(),
                end_date=(datetime.now() + timedelta(days=7)).date(),
                available_slots=5,
                is_hot=True
            )
            db.session.add(tour)
            db.session.commit()
            
            assert tour.is_hot == True


class TestBookingModel:
    """Тесты модели бронирования"""
    
    def test_create_booking(self, app):
        """Тест создания бронирования"""
        with app.app_context():
            user = User(username='testuser', email='test@example.com', password='hashed_password')
            db.session.add(user)
            
            tour = Tour(
                title='Test Tour',
                description='Test Description',
                country='Russia',
                city='Moscow',
                price=50000.0,
                start_date=datetime.now().date(),
                end_date=(datetime.now() + timedelta(days=7)).date(),
                available_slots=10
            )
            db.session.add(tour)
            db.session.commit()
            
            booking = Booking(
                user_id=user.id,
                tour_id=tour.id,
                number_of_people=2
            )
            db.session.add(booking)
            db.session.commit()
            
            found_booking = Booking.query.filter_by(user_id=user.id).first()
            assert found_booking is not None
            assert found_booking.number_of_people == 2


class TestReviewModel:
    """Тесты модели отзыва"""
    
    def test_create_review(self, app):
        """Тест создания отзыва"""
        with app.app_context():
            user = User(username='testuser', email='test@example.com', password='hashed_password')
            db.session.add(user)
            
            tour = Tour(
                title='Test Tour',
                description='Test Description',
                country='Russia',
                city='Moscow',
                price=50000.0,
                start_date=datetime.now().date(),
                end_date=(datetime.now() + timedelta(days=7)).date(),
                available_slots=10
            )
            db.session.add(tour)
            db.session.commit()
            
            review = Review(
                user_id=user.id,
                tour_id=tour.id,
                rating=5,
                comment='Great tour!'
            )
            db.session.add(review)
            db.session.commit()
            
            found_review = Review.query.filter_by(user_id=user.id).first()
            assert found_review is not None
            assert found_review.rating == 5
            assert found_review.comment == 'Great tour!'


class TestTourTypes:
    """Тесты типов туров"""
    
    def test_cruise_tour(self, app):
        """Тест круизного тура"""
        with app.app_context():
            tour = Tour(
                title='Cruise Tour',
                description='Test',
                country='Italy',
                city='Rome',
                price=100000.0,
                start_date=datetime.now().date(),
                end_date=(datetime.now() + timedelta(days=7)).date(),
                available_slots=10,
                tour_type='cruise'
            )
            db.session.add(tour)
            db.session.commit()
            
            assert tour.tour_type == 'cruise'
    
    def test_resort_tour(self, app):
        """Тест курортного тура"""
        with app.app_context():
            tour = Tour(
                title='Resort Tour',
                description='Test',
                country='Thailand',
                city='Phuket',
                price=80000.0,
                start_date=datetime.now().date(),
                end_date=(datetime.now() + timedelta(days=7)).date(),
                available_slots=10,
                tour_type='resort'
            )
            db.session.add(tour)
            db.session.commit()
            
            assert tour.tour_type == 'resort'
    
    def test_business_tour(self, app):
        """Тест бизнес-тура"""
        with app.app_context():
            tour = Tour(
                title='Business Tour',
                description='Test',
                country='USA',
                city='New York',
                price=150000.0,
                start_date=datetime.now().date(),
                end_date=(datetime.now() + timedelta(days=7)).date(),
                available_slots=10,
                tour_type='business'
            )
            db.session.add(tour)
            db.session.commit()
            
            assert tour.tour_type == 'business'
    
    def test_exclusive_tour(self, app):
        """Тест эксклюзивного тура"""
        with app.app_context():
            tour = Tour(
                title='Exclusive Tour',
                description='Test',
                country='Brazil',
                city='Rio',
                price=200000.0,
                start_date=datetime.now().date(),
                end_date=(datetime.now() + timedelta(days=7)).date(),
                available_slots=10,
                tour_type='exclusive'
            )
            db.session.add(tour)
            db.session.commit()
            
            assert tour.tour_type == 'exclusive'
