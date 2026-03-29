# app/views/tour.py

from flask import Blueprint, render_template, request, redirect, url_for, flash, abort
from flask_login import login_required, current_user
from ..models import db, Tour, Review, Booking, TourForm
from ..forms import ReviewForm, BookingForm

bp = Blueprint('tour', __name__)

@bp.route('/tour/<int:tour_id>', methods=['GET', 'POST'])
def tour_detail(tour_id):
    tour = Tour.query.get_or_404(tour_id)
    reviews = Review.query.filter_by(tour_id=tour_id).all()

    review_form = ReviewForm()
    booking_form = BookingForm()

    if review_form.validate_on_submit() and review_form.submit_review.data:
        if not current_user.is_authenticated:
            flash('Для добавления отзыва нужно войти в аккаунт.')
            return redirect(url_for('auth.login'))
        review = Review(
            user_id=current_user.id,
            tour_id=tour_id,
            rating=review_form.rating.data,
            comment=review_form.comment.data
        )
        db.session.add(review)
        db.session.commit()
        return redirect(url_for('tour.tour_detail', tour_id=tour_id))

    if request.method == 'POST':
        rating = request.form.get('rating')
        comment = request.form.get('comment')
        
        # Проверка данных
        if not rating or not comment:
            flash('Пожалуйста, заполните все поля', 'danger')
        elif len(comment) < 10:
            flash('Комментарий должен содержать минимум 10 символов', 'danger')
        else:
            review = Review(
                rating=int(rating),
                comment=comment,
                user_id=current_user.id,
                tour_id=tour.id
            )
            db.session.add(review)
            db.session.commit()
            flash('Ваш отзыв успешно добавлен!', 'success')
            return redirect(url_for('tour.tour_detail', tour_id=tour.id))


    if booking_form.validate_on_submit() and booking_form.submit_booking.data:
        
        

        if not current_user.is_authenticated:
            flash('Чтобы забронировать тур, войдите в аккаунт.')
            return redirect(url_for('auth.login'))
        booking = Booking(
            user_id=current_user.id,
            tour_id=tour_id,
            number_of_people=booking_form.number_of_people.data
        )

        if booking.number_of_people > tour.available_slots:
            flash(f'Недостаточно мест! Доступно: {tour.available_slots}', 'danger')
            return redirect(url_for('tour.tour_detail', tour_id=tour.id))

        tour.available_slots -= booking.number_of_people
        db.session.add(booking)
        db.session.commit()
        flash('Тур успешно забронирован!')
        return redirect(url_for('tour.tour_detail', tour_id=tour_id))

    return render_template('tour/detail.html', tour=tour, reviews=reviews,
                           review_form=review_form, booking_form=booking_form)


@bp.route('/tours/<int:tour_id>/edit', methods=['GET', 'POST'])
@login_required
def edit_tour(tour_id):
    tour = Tour.query.get_or_404(tour_id)
    if not current_user.is_admin and not current_user.is_manager:
        abort(403)
    form = TourForm(obj=tour)
    if form.validate_on_submit():
        form.populate_obj(tour)
        db.session.commit()
        flash('Тур успешно обновлён.', 'success')
        return redirect(url_for('tour.tour_detail', tour_id=tour.id))
    return render_template('edit_tour.html', form=form, tour=tour)



@bp.route('/delete_review/<int:review_id>', methods=['POST'])
@login_required
def delete_review(review_id):
    review = Review.query.get_or_404(review_id)
    if current_user.is_admin or current_user.is_manager or current_user.id == review.user_id:
        db.session.delete(review)
        db.session.commit()
        flash('Отзыв успешно удалён.', 'success')
    else:
        flash('У вас нет прав для удаления этого отзыва.', 'danger')
    return redirect(url_for('tour.tour_detail', tour_id=review.tour_id))


@bp.route('/cancel_booking/<int:booking_id>', methods=['POST'])
@login_required
def cancel_booking(booking_id):
    booking = Booking.query.get_or_404(booking_id)

    if booking.user_id != current_user.id and not current_user.is_admin:
        flash('Недостаточно прав для отмены этого бронирования', 'danger')
        return redirect(url_for('main.my_bookings'))

    if booking.tour:
        booking.tour.available_slots += booking.number_of_people #Возвращаем места в тур

    db.session.delete(booking)
    db.session.commit()
    flash('Бронирование успешно отменено', 'success')
    return redirect(url_for('main.my_bookings'))
