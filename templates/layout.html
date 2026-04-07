# routes.py

from flask import render_template, redirect, url_for, flash, request, abort, send_file, make_response
# ВОССТАНОВЛЕН импорт login_user, logout_user, login_required, current_user из Flask-Login
from flask_login import login_user, logout_user, login_required, current_user
# Импортируем только нужные формы
# ВОССТАНОВЛЕН импорт LoginForm
from forms import ContactForm, LoginForm # Оставляем только нужные формы
# Если TovarForm и ProductCategoryForm нужны для скриптов наполнения, оставьте импорт:
from forms import TovarForm, ProductCategoryForm # Оставляем для скрипта наполнения, если не удалили

# Импортируем только оставшиеся модели (ProductCategory нужен для каталога, Tovar тоже)
from models import Tovar, ProductCategory, ContactRequest, User # <-- ВОССТАНОВЛЕН ИМПОРТ User для аутентификации
# ВОССТАНОВЛЕНЫ модели для админки/заявок (Klient, Employee и др.)
from models import Klient, Employee, Otdel, Dolzhnost, Dogovor, ZhurnalOtgruzkiTovara, Otchet # <-- ВОССТАНОВЛЕНЫ

from app import app, db, login_manager # <-- ВОССТАНОВЛЕН login_manager

# ВОССТАНОВЛЕНЫ декораторы ролей и wraps
from functools import wraps
from datetime import datetime # Нужен для получения текущего года и timestamp в ContactRequest
# Удаляем sqlalchemy импорты, если они не используются вне удаленных маршрутов/скриптов
from sqlalchemy import func # Нужен для count() и sum() в админке

# Удаляем импорты для PDF, CSV и Decimal, если они не используются вне экспорта (который удаляется)
# from reportlab.pdfgen import canvas
# from io import BytesIO
# from reportlab.lib.pagesizes import letter
# from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
# from reportlab.lib.styles import getSampleStyleSheet
# from reportlab.lib import colors
from decimal import Decimal # Оставляем Decimal для работы со стоимостью товаров (если будет CRUD через скрипт или консоль)


# ВОССТАНОВЛЕН user_loader (хотя он уже в app.py, его наличие здесь не помешает, но лучше оставить в app.py)
# @login_manager.user_loader
# def load_user(user_id):
#     if user_id is not None:
#         return User.query.get(int(user_id))
#     return None


# ВОССТАНОВЛЕНЫ декораторы ролей
def role_required(required_role):
    def decorator(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            if not current_user.is_authenticated:
                return login_manager.unauthorized() # Перенаправит на login_view
            if not current_user.has_role(required_role):
                flash('У вас нет прав доступа к этой странице.', 'warning')
                # Для авторизованных без прав - перенаправляем на главную
                return redirect(url_for('login') if not current_user.is_authenticated else url_for('index'))
            return f(*args, **kwargs)
        return decorated_function
    return decorator

def roles_required(*required_roles):
    def decorator(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            if not current_user.is_authenticated:
                return login_manager.unauthorized() # Перенаправит на login_view
            if not any(current_user.has_role(role) for role in required_roles):
                flash('У вас нет прав доступа к этой странице.', 'warning')
                 # Для авторизованных без прав - перенаправляем на главную
                return redirect(url_for('login') if not current_user.is_authenticated else url_for('index'))
            return f(*args, **kwargs)
        return decorated_function
    return decorator


# --- Маршруты аутентификации (ВОССТАНОВЛЕНЫ) ---

# Маршрут входа
@app.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('index')) # Если уже вошел, на главную
    form = LoginForm()
    if form.validate_on_submit():
        # Ищем пользователя по имени
        user = User.query.filter_by(username=form.username.data).first()
        # Проверяем пароль
        if user is None or not user.check_password(form.password.data):
            flash('Неверное имя пользователя или пароль', 'danger')
            return redirect(url_for('login')) # Остаемся на странице входа
        # Входим пользователя
        login_user(user, remember=form.remember_me.data)
        # Перенаправляем на страницу, куда хотел попасть пользователь, или на главную
        next_page = request.args.get('next')
        flash(f'С возвращением, {user.username}!', 'success')
        # Если пользователь - админ, перенаправляем на админ-панель после входа
        if user.is_admin():
            return redirect(url_for('admin_dashboard'))
        return redirect(next_page or url_for('index')) # Иначе на запрошенную страницу или главную

    # Для GET запроса просто рендерим шаблон входа
    current_year = datetime.now().year # Получаем текущий год для футера
    return render_template('login.html', title='Вход', form=form, current_year=current_year) # Нужен шаблон login.html

# Маршрут регистрации (оставлен для создания админа скриптом, не для публичного доступа)
# Если нужна публичная регистрация, нужно добавить декоратор login_required (для перенаправления)
# и проверку current_user.is_authenticated внутри функции
@app.route('/register', methods=['GET', 'POST'])
def register():
    # В упрощенном сайте без публичной регистрации, этот маршрут можно закомментировать или удалить совсем
    # Но если он нужен для создания админа скриптом, оставляем его доступным, но не линкуем в публичном меню
    form = RegistrationForm()
    if form.validate_on_submit():
        user = User(username=form.username.data, role='client') # По умолчанию роль client
        user.set_password(form.password.data)
        try:
            db.session.add(user)
            db.session.commit()
            flash('Пользователь успешно зарегистрирован (через админ-интерфейс или скрипт).', 'success')
            # TODO: Решить куда перенаправлять после регистрации (если это не публичная регистрация)
            # Например, на страницу входа или страницу управления пользователями для админа
            return redirect(url_for('login'))
        except Exception as e:
            db.session.rollback()
            flash(f'Произошла ошибка при регистрации.', 'danger')
            print(f"Ошибка при добавлении пользователя в БД (регистрация): {e}")
    # Нужен шаблон register.html
    current_year = datetime.now().year # Получаем текущий год для футера
    return render_template('register.html', title='Регистрация', form=form, current_year=current_year) # Нужен шаблон register.html


@app.route('/logout')
@login_required # Доступ только для авторизованных
def logout():
    logout_user()
    flash('Вы вышли из системы.', 'info')
    return redirect(url_for('index')) # Перенаправляем на главную после выхода


# --- Общие маршруты (Публичные) ---

@app.route('/')
@app.route('/index')
# Главная страница должна быть публичной
# @login_required # <--- УДАЛЕНО или ЗАКОММЕНТИРОВАНО
def index():
    # Если пользователь админ, перенаправляем его на админ-панель (если он авторизован)
    if current_user.is_authenticated and current_user.is_admin():
        return redirect(url_for('admin_dashboard'))
    # Для всех остальных (неавторизованных и авторизованных не-админов) показываем главную
    current_year = datetime.now().year # Получаем текущий год
    return render_template('index.html', title='Главная', current_year=current_year) # Передаем год

@app.route('/about')
# Если доступна всем, удаляем декоратор login_required
# @login_required
def about():
    current_year = datetime.now().year # Получаем текущий год
    return render_template('company/about.html', title='О компании', current_year=current_year) # Передаем год

# TODO: Добавить маршрут для страницы "Бизнес-процессы"
@app.route('/how_we_work')
# Если доступна всем, удаляем декоратор login_required
# @login_required
def how_we_work():
    current_year = datetime.now().year # Получаем текущий год
    return render_template('company/how_we_work.html', title='Как мы работаем', current_year=current_year) # Нужен шаблон company/how_we_work.html

@app.route('/contacts', methods=['GET', 'POST'])
# Если доступна всем, удаляем декоратор login_required
# @login_required
def contacts():
    form = ContactForm() # Форма заявки

    if form.validate_on_submit():
        # TODO: Логика отправки данных из формы заявки на Email (опционально)
        # Если настроена отправка email, поместите код здесь
        # Например, использование Flask-Mail или smtplib
        # from flask_mail import Mail, Message # Нужен импорт
        # mail = Mail(app) # Нужна инициализация mail в app.py или другом месте
        # msg = Message("Новая заявка с сайта МУП 'Предприятие'", sender="ваш_email@example.com", recipients=["email_менеджера@mup.ru"])
        # msg.body = f"Имя/Организация: {form.name.data}\nТелефон: {form.phone.data}\nEmail: {form.email.data or 'Не указан'}\nСообщение:\n{form.message.data}"
        # try:
        #     mail.send(msg)
        #     print("--- EMAIL ОТПРАВЛЕН ---") # Опционально для отладки
        # except Exception as e:
        #      print(f"Ошибка при отправке email: {e}") # Вывод ошибки email в консоль


        # --- Сохранение заявки в базу данных ContactRequest ---
        try:
            new_contact_request = ContactRequest(
                name=form.name.data,
                phone=form.phone.data,
                email=form.email.data if form.email.data else None, # Сохраняем None если поле Email пустое
                message=form.message.data,
                timestamp=datetime.utcnow() # Устанавливаем текущее время UTC
            )
            db.session.add(new_contact_request)
            db.session.commit()
            flash('Ваша заявка успешно отправлена! Мы свяжемся с вами в ближайшее время.', 'success')
            print("--- Заявка успешно сохранена в БД ---") # Опционально для отладки
        except Exception as e:
            db.session.rollback() # Откатываем изменения, если произошла ошибка
            flash('Произошла ошибка при сохранении заявки. Пожалуйста, попробуйте позже.', 'danger')
            print(f"Ошибка при сохранении заявки в БД: {e}") # Вывод ошибки в консоль для отладки


        # Перенаправляем пользователя независимо от успешности сохранения в БД или отправки Email,
        # но с разными флэш-сообщениями
        return redirect(url_for('contacts')) # Перенаправляем обратно на страницу контактов

    # TODO: Получить контактные данные (адрес, телефон, email) для отображения в шаблоне (если они динамические)
    # static_contact_info = {
    #     'phone': '+7 (123) 456-78-90',
    #     'email': 'info@mup-example.ru',
    #     'address': 'г. Ижевск, ул. Ленина, д. 136'
    # }
    current_year = datetime.now().year # Получаем текущий год
    return render_template('company/contacts.html', title='Контакты', form=form, current_year=current_year) # Нужен шаблон company/contacts.html


# Список всех товаров (Каталог)
@app.route('/goods')
# Добавляем декоратор @login_required, так как теперь есть авторизация
@login_required
def list_goods():
    # Получаем все основные категории и товары для каталога
    categories = ProductCategory.query.order_by('nazvanie_kategorii').all()
    popular_categories = ProductCategory.query.filter_by(is_popular=True).order_by('nazvanie_kategorii').all()

    # Создаем словарь {категория: список_товаров}
    categories_with_products = {
        category: category.tovary for category in categories # Используем .tovary напрямую
    }

    # TODO: Возможно, добавить заглушки для "Услуги и сервисы", "Статьи" и других разделов, если они статичные
    current_year = datetime.now().year # Получаем текущий год
    return render_template('catalog.html',
                           title='Каталог товаров',
                           categories=categories,
                           popular_categories=popular_categories,
                           categories_with_products=categories_with_products,
                           current_year=current_year # Передаем год
                          )

# TODO: Добавить маршрут для детальной страницы товара (опционально для простого сайта)
@app.route('/goods/<int:tovar_id>')
# Добавляем декоратор @login_required
@login_required
def view_tovar(tovar_id):
    tovar = Tovar.query.get_or_404(tovar_id)
    current_year = datetime.now().year # Получаем текущий год
    return render_template('view_tovar.html', title=tovar.nazvanie_tovara, tovar=tovar, current_year=current_year) # Нужен шаблон view_tovar.html


# --- ВОССТАНОВЛЕНЫ маршруты для Администраторов и сотрудников ---

# Админ-панель (восстановлена)
@app.route('/admin')
@login_required # Доступ только для авторизованных
@role_required('admin') # Доступ только для админа
def admin_dashboard():
    # TODO: Собрать и передать актуальную статистику по всем сущностям
    total_users = User.query.count()
    total_contact_requests = ContactRequest.query.count() # Пример получения количества заявок контактов
    total_tovary = Tovar.query.count()
    # TODO: Добавить статистику по другим сущностям (клиенты, сотрудники, заявки Zayavka, договоры и т.д.)
    # from sqlalchemy import func # Нужен для func.count()
    # contact_requests_by_date = db.session.query(func.date(ContactRequest.timestamp), func.count()).group_by(func.date(ContactRequest.timestamp)).order_by(func.date(ContactRequest.timestamp)).all()


    current_year = datetime.now().year # Получаем текущий год
    return render_template('admin_dashboard.html',
                           title='Админ-панель',
                           total_users=total_users,
                           total_contact_requests=total_contact_requests,
                           total_tovary=total_tovary,
                           # TODO: Передать другую статистику
                           current_year=current_year
                           )
# TODO: Нужен шаблон admin_dashboard.html (восстановить или создать заново)


# Список всех заявок ContactRequest
@app.route('/admin/contact_requests')
@login_required
@roles_required('employee', 'admin') # Доступ для сотрудников и админов
def admin_list_contact_requests():
    # Получаем все заявки из таблицы contact_requests, сортируем по дате
    all_requests = ContactRequest.query.order_by(ContactRequest.timestamp.desc()).all()
    current_year = datetime.now().year # Получаем текущий год
    return render_template('admin_list_contact_requests.html',
                           title='Список заявок (Контакты)',
                           requests=all_requests, # Передаем список заявок
                           current_year=current_year
                          )
# TODO: Нужен шаблон admin_list_contact_requests.html (восстановить или создать заново)


# Детальный просмотр заявки ContactRequest
@app.route('/admin/contact_requests/<int:request_id>')
@login_required
# Уберем лишние повторяющиеся декораторы перед функцией (была ошибка при копировании)
# @roles_required('employee', 'admin') # <--- Удалить или закомментировать эту строку
def admin_view_contact_request(request_id):
    # Получаем конкретную заявку по ID или возвращаем 404
    contact_request = ContactRequest.query.get_or_404(request_id)
    current_year = datetime.now().year # Получаем текущий год

    # TODO: Возможно, добавить форму для изменения статуса или добавления комментария к заявке

    return render_template('admin_view_contact_request.html',
                           title=f'Заявка #{contact_request.id}',
                           request=contact_request, # Передаем объект заявки
                           current_year=current_year
                          )
# TODO: Нужен шаблон admin_view_contact_request.html (восстановить или создать заново)


# TODO: Маршрут для изменения статуса заявки ContactRequest (если статусы будут)
# @app.route('/admin/contact_requests/<int:request_id>/change_status', methods=['POST'])
# @login_required
# @roles_required('employee', 'admin')
# def admin_change_contact_request_status(request_id):
#     # ... логика изменения статуса ...
#     pass


# TODO: Маршрут для удаления заявки ContactRequest
# @app.route('/admin/contact_requests/<int:request_id>/delete', methods=['POST'])
# @login_required
# @roles_required('admin') # Только админ может удалять
# def admin_delete_contact_request(request_id):
#     # ... логика удаления ...
#     pass


# TODO: Остальные маршруты админки (удалены в упрощенной версии)
# @app.route('/admin/users') ...
# @app.route('/admin/goods') ... # CRUD товаров (можно оставить, если нужен интерфейс для наполнения/редактирования товаров)
# @app.route('/admin/goods/add') ...
# @app.route('/admin/goods/<int:goods_id>/edit') ...
# @app.route('/admin/goods/<int:goods_id>/delete') ...
# @app.route('/admin/clients') ...
# @app.route('/admin/employees') ...
# @app.route('/admin/departments') ...
# @app.route('/admin/positions') ...
# @app.route('/agreements') ...
# @app.route('/shipment_journal') ...
# @app.route('/reports') ...
# @app.route('/admin/export/purchases') ...