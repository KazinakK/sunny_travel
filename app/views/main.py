# app/views/main.py

from flask import Blueprint, render_template
from flask_login import login_required, current_user
from ..models import Tour, Booking

bp = Blueprint('main', __name__)

@bp.route('/')
def index():
    # Получаем 5 горячих туров и 5 обычных для отображения на главной
    hot_tours = Tour.query.filter_by(is_hot=True).limit(5).all()
    recent_tours = Tour.query.order_by(Tour.start_date.asc()).limit(5).all()
    return render_template('index.html', hot_tours=hot_tours, recent_tours=recent_tours)

@bp.route('/hot')
def hot_tours():
    hot_tours = Tour.query.filter_by(is_hot=True).all()
    return render_template('hot_tours.html', hot_tours=hot_tours)

@bp.route('/my-bookings')
@login_required
def my_bookings():
    bookings = Booking.query.filter_by(user_id=current_user.id).all()
    return render_template('dashboard.html', bookings=bookings)
