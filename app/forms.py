from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField, IntegerField, TextAreaField, RadioField, SubmitField, BooleanField, FloatField, DateField, SelectField
from wtforms.validators import DataRequired, Email, EqualTo, Length, NumberRange
from flask_wtf.file import MultipleFileField, FileAllowed

class LoginForm(FlaskForm):
    email = StringField('Email', validators=[DataRequired(), Email()])
    password = PasswordField('Пароль', validators=[DataRequired()])
    remember = BooleanField("Запомнить меня")
    submit = SubmitField('Войти')

class RegisterForm(FlaskForm):
    username = StringField('Имя пользователя', validators=[DataRequired(), Length(min=3, max=30)])
    email = StringField('Email', validators=[DataRequired(), Email()])
    password = PasswordField('Пароль', validators=[DataRequired(), Length(min=6)])
    confirm_password = PasswordField('Повторите пароль', validators=[EqualTo('password')])
    submit = SubmitField('Зарегистрироваться')

class ReviewForm(FlaskForm):
   from flask_wtf import FlaskForm
from wtforms import IntegerField, TextAreaField, SubmitField
from wtforms.validators import InputRequired, NumberRange

class ReviewForm(FlaskForm):
    rating = IntegerField("Оценка", validators=[InputRequired(), NumberRange(min=1, max=5)])
    comment = TextAreaField("Комментарий", validators=[InputRequired()])
    submit_review = SubmitField("Отправить отзыв")


class BookingForm(FlaskForm):
    number_of_people = IntegerField('Количество человек', validators=[DataRequired(), NumberRange(min=1, max=10)])
    submit_booking = SubmitField('Забронировать тур')

class AddTourForm(FlaskForm):
    images = MultipleFileField('Фотографии тура', validators=[
        FileAllowed(['jpg', 'jpeg', 'png'], 'Разрешены только изображения')

    ])

    title = StringField("Название", validators=[DataRequired()])
    country = StringField("Страна", validators=[DataRequired()])
    city = StringField("Город", validators=[DataRequired()])
    description = TextAreaField("Описание")
    start_date = DateField("Дата начала", validators=[DataRequired()])
    end_date = DateField("Дата окончания", validators=[DataRequired()])
    price = IntegerField("Цена", validators=[DataRequired()])
    available_slots = IntegerField("Свободных мест", validators=[DataRequired()])
    is_hot = BooleanField("Горящий тур")
    tour_type = SelectField("Тип тура", choices=[
        ('cruise', 'Круизный'),
        ('resort', 'Курортный'),
        ('tourist', 'Туристический'),
        ('business', 'Бизнес'),
        ('exclusive', 'Эксклюзивный')
    ], default='tourist')
    submit = SubmitField("Добавить тур")