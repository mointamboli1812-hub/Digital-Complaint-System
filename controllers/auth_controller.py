from flask import Blueprint, render_template, request, redirect, flash, session
from werkzeug.security import generate_password_hash, check_password_hash
from models.user_model import UserModel

auth_controller = Blueprint('auth_controller', __name__)


@auth_controller.route('/register', methods=['GET', 'POST'])
def register():
    # Redirect if already logged in
    if session.get('user_id') and session.get('role'):
        if session['role'] == 'admin':
            return redirect('/admin/dashboard')
        else:
            return redirect('/user/dashboard')

    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        phone = request.form.get('phone')
        password = request.form.get('password')

        if not name or not email or not phone or not password:
            flash("All fields are required.", "danger")
            return redirect('/register')

        existing_user = UserModel.get_user_by_email(email)
        if existing_user:
            flash("Email already registered!", "danger")
            return redirect('/register')

        password_hash = generate_password_hash(password)
        UserModel.create_user(name, email, phone, password_hash)

        flash("Registration successful! Please login.", "success")
        return redirect('/login')

    return render_template('register.html')


@auth_controller.route('/login', methods=['GET', 'POST'])
def login():
    # Redirect if already logged in
    if session.get('user_id') and session.get('role'):
        if session['role'] == 'admin':
            return redirect('/admin/dashboard')
        else:
            return redirect('/user/dashboard')

    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')

        user = UserModel.get_user_by_email(email)

        if not user:
            flash("Invalid email or password", "danger")
            return redirect('/login')

        if not check_password_hash(user['password'], password):
            flash("Incorrect password", "danger")
            return redirect('/login')

        session.clear()
        session['user_id'] = user['user_id']
        session['name'] = user['name']
        session['role'] = user['role']

        flash("Logged in successfully!", "success")

        if user['role'] == 'admin':
            return redirect('/admin/dashboard')
        else:
            return redirect('/user/dashboard')

    return render_template('login.html')


@auth_controller.route('/logout')
def logout():
    session.clear()
    flash("Logged out successfully!", "info")
    return redirect('/login')
