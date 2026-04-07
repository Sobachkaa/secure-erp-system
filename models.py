# models.py

from app import db
from flask_login import UserMixin # <-- ВОССТАНОВЛЕН ИМПОРТ для модели User
from werkzeug.security import generate_password_hash, check_password_hash # <-- ВОССТАНОВЛЕН ИМПОРТ для хеширования паролей
from datetime import datetime, date # Импортируем datetime и date для полей даты/времени
from decimal import Decimal # Оставляем Decimal для работы с Numeric


# --- Модель для аутентификации ---
# ВОССТАНОВЛЕНА модель User
class User(UserMixin, db.Model): # <-- ВОТ ЭТО ОПРЕДЕЛЕНИЕ КЛАССА User
    __tablename__ = 'users'

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(64), unique=True, index=True, nullable=False)
    password_hash = db.Column(db.String(128), nullable=False)
    role = db.Column(db.String(20), default='client', nullable=False)
    employee_id = db.Column(db.Integer, db.ForeignKey('employees.kod_sotrudnika'), unique=True, nullable=True)
    klient_id = db.Column(db.Integer, db.ForeignKey('klients.kod_klienta'), unique=True, nullable=True)

    # Отношения с обратными ссылками определены в Employee и Klient
    # employee = db.relationship('Employee', backref='user', uselist=False) # Удалено
    # klient = db.relationship('Klient', backref='user', uselist=False) # Удалено

    # Отношение к заявкам, где этот пользователь указан как оформитель
    # Связь Zayavka.submitter_user_id -> User.id (Many to One)
    submitted_zayavki = db.relationship('Zayavka', backref='submitter', lazy='dynamic', foreign_keys='Zayavka.submitter_user_id')


    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

    def has_role(self, required_role):
        return self.role == required_role

    def is_admin(self):
        return self.has_role('admin')

    def __repr__(self):
        return f"<User id={self.id} username='{self.username}' role='{self.role}'>"


# --- Модели для Каталога товаров и категорий (Оставляем) ---

class ProductCategory(db.Model):
    __tablename__ = 'product_categories'
    kod_kategorii = db.Column(db.Integer, primary_key=True)
    nazvanie_kategorii = db.Column(db.String(255), nullable=False, unique=True)
    is_popular = db.Column(db.Boolean, default=False) # Популярная категория

    # Связь с товарами определена через backref в модели Tovar ('category')
    # tovary = db.relationship('Tovar', backref='category', lazy='dynamic') # Определено через backref в Tovar

    def __repr__(self):
        return f"<ProductCategory {self.kod_kategorii}: '{self.nazvanie_kategorii}'>"


class Tovar(db.Model):
    __tablename__ = 'tovary'
    kod_tovara = db.Column(db.Integer, primary_key=True)
    nazvanie_tovara = db.Column(db.String(255), nullable=False)
    opisanie_tovara = db.Column(db.Text)
    stoimost_tovara = db.Column(db.Numeric(10, 2), nullable=False)
    image = db.Column(db.String(255), nullable=True) # Поле для пути к изображению
    kolichestvo_na_sklade = db.Column(db.Integer, default=0, nullable=False) # Количество на складе

    # Связь с категорией (Many to One: Many Tovar to One ProductCategory)
    # Связь с категорией определена через backref 'tovary' в ProductCategory
    category_id = db.Column(db.Integer, db.ForeignKey('product_categories.kod_kategorii'), nullable=True)
    category = db.relationship('ProductCategory', backref='tovary') # Явная связь с категорией И обратная ссылка

    # Связь с позициями товаров в заявках (DogovorTovar)
    # backref='tovar_item' создает свойство 'tovar_item' в DogovorTovar
    # dogovor_tovary_items = db.relationship('DogovorTovar', backref='tovar_item', lazy='dynamic') # Удалена в упрощ.версии, но нужна для заявок на товары в БД


    def __repr__(self):
        category_name = self.category.nazvanie_kategorii if self.category else 'Без категории'
        return f"<Tovar {self.kod_tovara}: '{self.nazvanie_tovara}' Price={self.stoimost_tovara} Category='{category_name}' Stock={self.kolichestvo_na_sklade}>"


# --- ВОССТАНОВЛЕНЫ модели по ER-диаграмме (нужны для заявок и админки) ---

# Модель для справочника Должностей
class Dolzhnost(db.Model):
    __tablename__ = 'dolzhnosti'
    kod_dolzhnosti = db.Column(db.Integer, primary_key=True)
    nazvanie_dolzhnosti = db.Column(db.String(255), nullable=False, unique=True)
    # Связь с сотрудниками (One to Many), backref создает 'dolzhnost' в Employee
    employees = db.relationship('Employee', backref='dolzhnost', lazy='dynamic')

    def __repr__(self):
        return f"<Dolzhnost {self.kod_dolzhnosti}: '{self.nazvanie_dolzhnosti}'>"


# Модель для справочника Клиентов
class Klient(db.Model):
    __tablename__ = 'klients'
    kod_klienta = db.Column(db.Integer, primary_key=True)
    nazvanie_kompanii = db.Column(db.String(255), nullable=True) # Added nullable=True
    adres_kompanii = db.Column(db.String(255), nullable=True) # Added nullable=True
    familiya = db.Column(db.String(100), nullable=True) # Made nullable
    imya = db.Column(db.String(100), nullable=True) # Made nullable
    otchestvo = db.Column(db.String(100), nullable=True) # Made nullable
    email = db.Column(db.String(255), unique=True, nullable=True) # Added nullable=True
    nomer_telefona = db.Column(db.String(20), unique=True, nullable=True) # Added nullable=True

    # Связь с заявками (One to Many), backref создает 'klient' в Zayavka
    zayavki = db.relationship('Zayavka', backref='klient', lazy='dynamic')
    # Связь с договорами (One to Many), backref создает 'klient' в Dogovor
    dogovory = db.relationship('Dogovor', backref='klient', lazy='dynamic')
    # Связь с пользователем (1 к 1)
    # backref='klient' создает свойство 'klient' в User
    user = db.relationship('User', backref='klient', uselist=False)


    def __repr__(self):
         if self.nazvanie_kompanii:
             return f"<Klient {self.kod_klienta}: Company='{self.nazvanie_kompanii}'>"
         elif self.familiya and self.imya:
             return f"<Klient {self.kod_klienta}: Person='{self.familiya} {self.imya}'>"
         return f"<Klient {self.kod_klienta}>"


# Модель для справочника Отделов
class Otdel(db.Model):
    __tablename__ = 'otdely'
    kod_otdela = db.Column(db.Integer, primary_key=True)
    nazvanie_otdela = db.Column(db.String(255), nullable=False, unique=True)
    # Связь с сотрудниками (One to Many), backref создает 'otdel' в Employee
    employees = db.relationship('Employee', backref='otdel', lazy='dynamic')

    def __repr__(self):
        return f"<Otdel {self.kod_otdela}: '{self.nazvanie_otdela}'>"


# Модель для сущности Сотрудник
class Employee(db.Model):
    __tablename__ = 'employees'
    kod_sotrudnika = db.Column(db.Integer, primary_key=True)
    familiya = db.Column(db.String(100), nullable=False)
    imya = db.Column(db.String(100), nullable=False)
    otchestvo = db.Column(db.String(100), nullable=True) # Made nullable
    data_rozhdeniya = db.Column(db.Date, nullable=True) # Made nullable
    email = db.Column(db.String(255), unique=True, nullable=True) # Added nullable=True
    mobilnyi_telefon = db.Column(db.String(20), unique=True, nullable=True) # Added nullable=True
    stazh = db.Column(db.Integer, nullable=True) # Made nullable

    # Foreign Keys для связей с Отделом и Должностью
    kod_otdela = db.Column(db.Integer, db.ForeignKey('otdely.kod_otdela'), nullable=True) # Made nullable
    kod_dolzhnosti = db.Column(db.Integer, db.ForeignKey('dolzhnosti.kod_dolzhnosti'), nullable=True) # Made nullable

    # Отношение с пользователем (1 к 1)
    # backref='employee' создает свойство 'employee' в User
    user = db.relationship('User', backref='employee', uselist=False)


    # Отношения с обратными ссылками определены в Dogovor, ZhurnalOtgruzkiTovara, Otchet
    dogovory = db.relationship('Dogovor', backref='sotrudnik', lazy='dynamic') # Связь с договорами (One to Many)
    shipment_logs = db.relationship('ZhurnalOtgruzkiTovara', foreign_keys='ZhurnalOtgruzkiTovara.otvetstvennyi_sotrudnik_id', backref='otvetstvennyi_sotrudnik', lazy='dynamic') # Связь с записями журнала (One to Many)
    otchety = db.relationship('Otchet', backref='sotrudnik', lazy='dynamic') # Связь с отчетами (One to Many)


    def __repr__(self):
        return f"<Employee {self.kod_sotrudnika}: '{self.familiya} {self.imya}'>"


# Модель для сущности Заявка (нужна для связи с DogovorTovar)
class Zayavka(db.Model):
    __tablename__ = 'zayavki'
    kod_zapisi = db.Column(db.Integer, primary_key=True)
    nomer_zayavki = db.Column(db.Integer, unique=True, nullable=False)
    kod_klienta = db.Column(db.Integer, db.ForeignKey('klients.kod_klienta'), nullable=False)
    submitter_user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True) # Пользователь, который оформил заявку
    data_registratsii = db.Column(db.Date, default=datetime.utcnow().date()) # Использование date() для типа Date
    opisanie_zayavki = db.Column(db.Text, nullable=True) # TODO: Возможно, переименовать в subject/description. Made nullable
    kod_uslugi = db.Column(db.Integer, nullable=True) # TODO: Possibly ForeignKey to a Services table. Made nullable=True
    status_zayavki = db.Column(db.String(50), default='Новая', nullable=False)

    # Статусы для заявки (для удобства, можно вынести в константы)
    STATUS_CHOICES = [
        ('Новая', 'Новая'),
        ('В обработке', 'В обработке'),
        ('Ожидает оплаты', 'Ожидает оплаты'),
        ('Оплачена', 'Оплачена'),
        ('В работе', 'В работе'),
        ('Выполнена', 'Выполнена'),
        ('Отменена', 'Отменена'),
    ]

    def get_status_display(self):
         for status, display in self.STATUS_CHOICES:
              if status == self.status_zayavki:
                   return display
         return self.status_zayavki


    # Связь с клиентом (Many to One) определена через backref в Klient ('zayavki')
    # klient = db.relationship('Klient') # Удалено

    # Связь с пользователем (Many to One) определена через backref в User ('submitted_zayavki')
    # submitter = db.relationship('User') # Удалено

    # Связь с позициями товаров в заявке (One to Many)
    items = db.relationship('DogovorTovar', backref='zayavka', lazy='dynamic')

    # Связь с договором (1 к 1) определена через backref в Dogovor ('zayavka')
    # dogovor = db.relationship('Dogovor', backref='zayavka', uselist=False) # Удалено


    def __repr__(self):
         return f"<Zayavka {self.kod_zapisi}: №{self.nomer_zayavki} Status='{self.status_zayavki}'>"


# Модель для позиций товаров в заявке
class DogovorTovar(db.Model):
    __tablename__ = 'dogovor_tovary'
    # Это модель для позиций товаров ВНУТРИ ЗАЯВКИ.

    id = db.Column(db.Integer, primary_key=True)

    zayavka_id = db.Column(db.Integer, db.ForeignKey('zayavki.kod_zapisi'), nullable=False)
    tovar_id = db.Column(db.Integer, db.ForeignKey('tovary.kod_tovara'), nullable=False)
    kolichestvo = db.Column(db.Integer, nullable=False)
    tsena_na_moment = db.Column(db.Numeric(10, 2), nullable=False)

    # Связь с заявкой (Many to One) определена через backref в Zayavka ('items')
    # zayavka = db.relationship('Zayavka') # Удалено

    # Связь с товаром (Many to One) определена через backref в Tovar ('dogovor_tovary_items')
    # tovar_item = db.relationship('Tovar') # Удалено


    def __repr__(self):
        # Используем getattr безопасно для tovar_item
        tovar_item = getattr(self, 'tovar_item', None)
        tovar_name = tovar_item.nazvanie_tovara if tovar_item else 'N/A'
        return f"<DogovorTovar id={self.id} ZayavkaID={self.zayavka_id} Tovar='{tovar_name}' Qty={self.kolichestvo}>"


# Модель для сущности Договор
class Dogovor(db.Model):
    __tablename__ = 'dogovory'
    # Primary key может быть строка или int. Если это номер, лучше String
    nomer_dogovora = db.Column(db.String(100), primary_key=True, unique=True, nullable=False) # Made String
    kod_klienta = db.Column(db.Integer, db.ForeignKey('klients.kod_klienta'), nullable=False)
    # Связь с заявкой (1 к 1)
    nomer_zayavki = db.Column(db.Integer, db.ForeignKey('zayavki.kod_zapisi'), unique=True, nullable=True) # Made nullable=True
    kod_sotrudnika = db.Column(db.Integer, db.ForeignKey('employees.kod_sotrudnika'), nullable=False) # Ответственный сотрудник
    data_zaklyucheniya = db.Column(db.Date, nullable=True) # Made nullable
    srok_deistviya = db.Column(db.Date, nullable=True) # Made nullable
    usloviya_dogovora = db.Column(db.Text, nullable=True) # Made nullable
    status_dogovora = db.Column(db.String(50), nullable=True) # Made nullable

    # Связь с клиентом (Many to One) определена через backref в Klient ('dogovory')
    # klient = db.relationship('Klient') # Удалено

    # Связь с сотрудником (Many to One) определена через backref в Employee ('dogovory')
    # sotrudnik = db.relationship('Employee') # Удалено

    # Связь с заявкой (1 к 1) определена через backref в Zayavka ('dogovor')
    # zayavka = db.relationship('Zayavka', backref='dogovor', uselist=False) # Удалено


    # Отношения с обратными ссылками определены в ZhurnalOtgruzkiTovara ('dogovor')
    shipment_logs = db.relationship('ZhurnalOtgruzkiTovara', backref='dogovor', lazy='dynamic')


    def __repr__(self):
        return f"<Dogovor {self.nomer_dogovora} (Zayavka: {self.nomer_zayavki}) Status='{self.status_dogovora}'>"


# Модель для записей журнала отгрузки товаров
class ZhurnalOtgruzkiTovara(db.Model):
    __tablename__ = 'zhurnal_otgruzki_tovara'
    nomer_zapisi = db.Column(db.Integer, primary_key=True)
    kod_uslugi = db.Column(db.Integer, nullable=True) # TODO: Возможно, ForeignKey to a Services table. Made nullable=True
    # Связь с договором (Many to One)
    nomer_dogovora = db.Column(db.String(100), db.ForeignKey('dogovory.nomer_dogovora'), nullable=False) # FK на String Dogovor
    data_vypolneniya = db.Column(db.Date, nullable=True) # Made nullable
    otvetstvennyi_sotrudnik_id = db.Column(db.Integer, db.ForeignKey('employees.kod_sotrudnika'), nullable=False)
    zaklyuchenie = db.Column(db.Text, nullable=True) # Описание отгрузки? Made nullable

    # Связь с договором (Many to One) определена через backref в Dogovor ('shipment_logs')
    # dogovor = db.relationship('Dogovor') # Удалено

    # Связь с сотрудником (Many to One) определена через foreign_keys и backref в Employee ('shipment_logs')
    # otvetstvennyi_sotrudnik = db.relationship('Employee') # Удалено

    # Связь с отчетами (1 к 1)
    otchet = db.relationship('Otchet', backref='zhurnal_otgruzki', uselist=False)


    def __repr__(self):
        return f"<ZhurnalOtgruzki {self.nomer_zapisi} (Dogovor: {self.nomer_dogovora}) Date={self.data_vypolneniya}>"


# Модель для сущности Отчет
class Otchet(db.Model):
    __tablename__ = 'otchety'
    # Primary key может быть строка или int
    nomer_otcheta = db.Column(db.String(100), primary_key=True, unique=True, nullable=False) # Made String
    # Связь с записью журнала (1 к 1)
    nomer_zapisi_zhurnala = db.Column(db.Integer, db.ForeignKey('zhurnal_otgruzki_tovara.nomer_zapisi'), unique=True, nullable=True) # Made nullable=True
    kod_sotrudnika = db.Column(db.Integer, db.ForeignKey('employees.kod_sotrudnika'), nullable=False) # Кто составил отчет
    data_sostavleniya = db.Column(db.Date, default=datetime.utcnow().date()) # Использование date() для типа Date
    opisanie_otcheta = db.Column(db.Text, nullable=True) # Содержание отчета Made nullable
    status = db.Column(db.String(50), nullable=True) # TODO: Статусы отчета (Черновик, Готов, Согласован и т.п.). Made nullable

    # Связь с записью журнала (1 к 1) определена через backref в ZhurnalOtgruzkiTovara ('otchet')
    # zhurnal_otgruzki = db.relationship('ZhurnalOtgruzkiTovara') # Удалено

    # Связь с сотрудником (Many to One) определена через backref в Employee ('otchety')
    # sotrudnik = db.relationship('Employee') # Удалено


    def __repr__(self):
        return f"<Otchet {self.nomer_otcheta} (Zhurnal: {self.nomer_zapisi_zhurnala}) Status='{self.status}'>"


# --- НОВАЯ МОДЕЛЬ: Для хранения заявок с сайта Контакты ---
class ContactRequest(db.Model): # <-- ДОБАВЛЕНА ЭТА МОДЕЛЬ
    __tablename__ = 'contact_requests' # Название таблицы в БД

    id = db.Column(db.Integer, primary_key=True) # Уникальный ID каждой заявки
    name = db.Column(db.String(255), nullable=False) # Имя или название организации
    phone = db.Column(db.String(20), nullable=False) # Телефон
    email = db.Column(db.String(255), nullable=True) # Email (может быть пустым)
    message = db.Column(db.Text, nullable=False) # Текст сообщения / интересующие товары
    timestamp = db.Column(db.DateTime, default=datetime.utcnow) # Дата и время получения заявки

    def __repr__(self):
        return f"<ContactRequest {self.id}: from '{self.name}' at {self.timestamp.strftime('%Y-%m-%d %H:%M')}>"