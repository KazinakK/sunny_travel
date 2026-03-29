from flask import Blueprint, render_template, redirect, url_for, request, flash
from flask_login import login_required, current_user
from ..models import db, Tour, User
from ..forms import AddTourForm
from werkzeug.utils import secure_filename
import os

bp = Blueprint('admin', __name__, url_prefix='/admin')

UPLOAD_FOLDER = os.path.join(os.getcwd(), 'app', 'static', 'uploads')
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@bp.route('/')
@login_required
def admin_panel():
    if not current_user.is_admin:
        flash('Доступ запрещен')
        return redirect(url_for('main.index'))

    tours = Tour.query.all()

    if current_user.is_admin:
        users = User.query.all()
    else:
        users = None  # Менеджер не видит пользователей

    return render_template('admin.html', users=users, tours=tours)

@bp.route('/update_role/<int:user_id>', methods=['POST'])
@login_required
def update_role(user_id):
    if not current_user.is_admin:
        flash('Доступ запрещен')
        return redirect(url_for('main.index'))

    user = User.query.get_or_404(user_id)
    new_role = request.form.get('role')

    if new_role not in ['admin', 'manager', 'user']:
        flash('Неверная роль')
        return redirect(url_for('admin.admin_panel'))

    user.role = new_role
    db.session.commit()
    flash(f'Роль пользователя {user.username} обновлена до "{new_role}"')
    return redirect(url_for('admin.admin_panel'))

@bp.route('/add', methods=['GET', 'POST'])
@login_required
def add_tour():
    if not (current_user.is_admin or current_user.is_manager):
        flash('Доступ запрещен')
        return redirect(url_for('main.index'))
    
    form = AddTourForm()
    if form.validate_on_submit():

        filenames = []
        if form.images.data:
            for file in form.images.data:
                if file.filename:
                    filename = secure_filename(file.filename)
                    file_path = os.path.join(UPLOAD_FOLDER, filename)
                    file.save(file_path)
                    filenames.append(filename)


        tour = Tour(

            title=form.title.data,
            description=form.description.data,
            country=form.country.data,
            city=form.city.data,
            price=form.price.data,
            start_date=form.start_date.data,
            end_date=form.end_date.data,
            available_slots=form.available_slots.data,
            is_hot=form.is_hot.data,
            tour_type=form.tour_type.data,
            images=",".join(filenames)
        )

        db.session.add(tour)
        db.session.commit()
        flash('Тур добавлен успешно!')
        return redirect(url_for('admin.admin_panel'))
    
    return render_template('add_tour.html', form=form)

@bp.route('/delete/<int:id>', methods=['POST'])
@login_required
def delete_tour(id):
    if not (current_user.is_admin or current_user.is_manager):
        flash('Доступ запрещен')
        return redirect(url_for('main.index'))
    
    # Найти тур по id
    tour = Tour.query.get(id)
    
    if not tour:
        flash('Тур не найден!')
        return redirect(url_for('admin.admin_panel'))

    # Удаление тура
    db.session.delete(tour)
    db.session.commit()
    
    flash('Тур успешно удален!')
    return redirect(url_for('admin.admin_panel'))


@bp.route('/delete_user/<int:id>', methods=['POST'])
@login_required
def delete_user(id):
    if not current_user.is_admin:
        flash('Доступ запрещен')
        return redirect(url_for('main.index'))

    user = User.query.get_or_404(id)

    if user.id == current_user.id:
        flash('Вы не можете удалить сами себя!')
        return redirect(url_for('admin.admin_panel'))

    db.session.delete(user)
    db.session.commit()
    flash(f'Пользователь {user.username} удален.')
    return redirect(url_for('admin.admin_panel'))
