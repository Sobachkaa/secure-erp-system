# forms.py

from flask_wtf import FlaskForm
# Убеждаемся, что все используемые типы полей импортированы
# Добавлены PasswordField, IntegerField, BooleanField
from wtforms import StringField, SubmitField, TextAreaField, SelectField, BooleanField, IntegerField, PasswordField # <-- ДОБАВЛЕНЫ
# Оставляем только нужные валидаторы
# Добавляем EqualTo, NumberRange (если нужны для других форм)
from wtforms.validators import DataRequired, Length, Email, Optional, NumberRange, EqualTo # <-- ДОБАВЛЕНЫ
from wtforms.validators import ValidationError # Импорт ValidationError

# Импортируем только оставшиеся модели
from models import Tovar, ProductCategory, ContactRequest # ContactRequest нужен для сохранения заявки
from decimal import Decimal # Импорт Decimal

# Импорт библиотеки для валидации email
import email_validator 

# --- ВОССТАНОВЛЕНЫ ФОРМЫ АУТЕНТИФИКАЦИИ ---
class RegistrationForm(FlaskForm):
    """Форма регистрации нового пользователя."""
    username = StringField('Имя пользователя', validators=[DataRequired(), Length(min=4, max=64)])
    password = PasswordField('Пароль', validators=[DataRequired()])
    confirm_password = PasswordField('Повторите пароль',
                                     validators=[DataRequired(), EqualTo('password', message='Пароли должны совпадать')])
    submit = SubmitField('Зарегистрироваться')

    # Пользовательский валидатор для проверки уникальности имени пользователя
    # TODO: Раскомментировать этот валидатор, если будет публичная регистрация
    # from models import User # Нужен импорт User
    # def validate_username(self, username):
    #     user = User.query.filter_by(username=username.data).first()
    #     if user:
    #         raise ValidationError('Это имя пользователя уже занято. Пожалуйста, выберите другое.')


class LoginForm(FlaskForm):
    """Форма входа для существующих пользователей."""
    username = StringField('Имя пользователя', validators=[DataRequired()])
    password = PasswordField('Пароль', validators=[DataRequired()])
    remember_me = BooleanField('Запомнить меня')
    submit = SubmitField('Войти')


# Удалены формы, связанные с заявками на товар (CreateRequestForm), клиентами, сотрудниками, бизнес-процессами
# class ContactForm(FlaskForm): ... # <-- Контактная форма ОСТАЕТСЯ, ее код ниже
# class KlientForm(FlaskForm): ...
# class EmployeeForm(FlaskForm): ...
# class OtdelForm(FlaskForm): ...
# class DolzhnostForm(FlaskForm): ...
# class ChangeZayavkaStatusForm(FlaskForm): ...
# class DogovorForm(FlaskForm): ...
# class ShipmentEntryForm(FlaskForm): ...
# class ReportForm(FlaskForm): ...


# --- Оставляем TovarForm и ProductCategoryForm, если планируется добавлять данные скриптом или через временный интерфейс ---
# Иначе их тоже можно удалить. Для простоты оставим их, они могут пригодиться.

class TovarForm(FlaskForm):
    """Форма для добавления/редактирования товара (через скрипт)."""
    nazvanie_tovara = StringField('Название товара', validators=[DataRequired(), Length(max=255)])
    # Добавляем поле для выбора категории
    category_id = SelectField('Категория', coerce=int, validators=[Optional()])
    opisanie_tovara = TextAreaField('Описание товара', validators=[Optional(), Length(max=500)], render_kw={"rows": 3})

    # Используем StringField для ввода Numeric
    stoimost_tovara = StringField('Стоимость товара', validators=[DataRequired()]) # Используем StringField для ввода Numeric

    submit = SubmitField('Сохранить товар')

    # Валидатор для поля стоимости (изменен для Decimal)
    def validate_stoimost_tovara(self, field):
        try:
            # Пробуем преобразовать ввод в Decimal
            # Заменяем запятую на точку для поддержки десятичных чисел
            value = Decimal(field.data.replace(',', '.'))
            if value < 0:
                 raise ValidationError('Стоимость не может быть отрицательной.')
            # Простая проверка на количество знаков после запятой
            if '.' in field.data:
                 decimal_part = field.data.split('.')[-1]
                 if len(decimal_part) > 2:
                      raise ValidationError('Стоимость может содержать не более 2 знаков после запятой.')
            # field.data = value # Удалено, конвертация в Decimal в маршруте

        except ValueError:
            # Если преобразование в Decimal не удалось
            raise ValidationError('Неверный формат стоимости. Используйте числа (например, 123.45 или 123,45).')

    # Наполняем choices для поля category_id при создании формы
    def __init__(self, *args, **kwargs):
        # Вызываем __init__ родительского класса
        super().__init__(*args, **kwargs)
        # Наполняем choices, получая категории из базы данных
        # Убедитесь, что база данных создана и в ней есть категории перед использованием этой формы
        try: # Добавляем try-except на случай, если формы создаются до создания БД или категорий
            self.category_id.choices = [(c.kod_kategorii, c.nazvanie_kategorii) for c in ProductCategory.query.order_by('nazvanie_kategorii').all()]
            self.category_id.choices.insert(0, (0, '--- Без категории ---')) # Опция "Без категории"
        except Exception as e:
            # В случае ошибки загрузки категорий (например, БД еще не создана), предоставляем заглушку
            #print(f"Ошибка при наполнении choices категории в TovarForm: {e}") # Отладочный вывод
            self.category_id.choices = [(0, '--- Ошибка загрузки категорий ---')] # Заглушка при ошибке


class ProductCategoryForm(FlaskForm):
    """Форма для добавления/редактирования категории товаров (через скрипт)."""
    nazvanie_kategorii = StringField('Название категории', validators=[DataRequired(), Length(max=255)])
    is_popular = BooleanField('Популярная категория')
    submit = SubmitField('Сохранить категорию')

    # TODO: Добавить валидатор уникальности названия категории


# --- Форма Заявки для раздела Контакты (КОД ОСТАЕТСЯ, НО УДАЛЯЮТСЯ ПОЛЯ ТОВАРА/КОЛ-ВА) ---
# Возвращаем ее код
class ContactForm(FlaskForm):
    """Форма обратной связи и заявки с сайта."""
    name = StringField('Ваше имя или название организации', validators=[DataRequired(), Length(max=255)])
    phone = StringField('Контактный телефон', validators=[DataRequired(), Length(max=20)])
    email = StringField('Email', validators=[Optional(), Email(), Length(max=255)]) # Email может быть опциональным

    # Удаляем поля product_id и quantity из этой формы, так как они связаны с заявкой на товар
    # product_id = SelectField('Выберите интересующий товар', coerce=int, validators=[Optional(strip_whitespace=True)])
    # quantity = IntegerField('Требуемое количество', validators=[Optional(), NumberRange(min=1, message='Количество должно быть не менее 1')])

    # Поле для текста сообщения, где клиент может перечислить интересующие товары
    message = TextAreaField('Текст сообщения / Описание задачи и интересующие товары', validators=[DataRequired(), Length(max=2000)], render_kw={"rows": 5})

    submit = SubmitField('Отправить заявку')

    # Удаляем пользовательский валидатор validate() из ContactForm, так как он проверял product_id/quantity/message
    # def validate(self, extra_validators=None):
    #     # ... логика валидации ...
    #     pass

    # Удаляем __init__ из ContactForm, так как он наполнял choices для product_id
    # def __init__(self, *args, **kwargs):
    #     super().__init__(*args, **kwargs)
    #     # ... наполнение choices ...