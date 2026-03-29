# app/views/search.py

from flask import Blueprint, render_template, request
from ..models import Tour

bp = Blueprint('search', __name__, url_prefix='/search')

@bp.route('/search')
def search_tours():
    query = request.args.get('q', '')
    only_hot = request.args.get('hot') == 'on'
    tour_type = request.args.get('tour_type', '')

    # Базовый запрос
    tours = Tour.query.filter(
        (Tour.title.ilike(f'%{query}%')) |
        (Tour.country.ilike(f'%{query}%')) |
        (Tour.city.ilike(f'%{query}%'))
    )

    # Фильтр "Горящий тур"
    if only_hot:
        tours = tours.filter(Tour.is_hot == True)

    # Фильтр по типу тура
    if tour_type:
        tours = tours.filter(Tour.tour_type == tour_type)

    return render_template('search.html', tours=tours.all(), query=query, hot=only_hot, tour_type=tour_type)