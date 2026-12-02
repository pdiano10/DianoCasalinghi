from flask import Blueprint, request, redirect, url_for, session, flash
from config import ADMIN_USER, ADMIN_PASS

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/login', methods=['POST'])
def login():
    username = request.form.get('username')
    password = request.form.get('password')
    if username == ADMIN_USER and password == ADMIN_PASS:
        session['logged_in'] = True
    else:
        flash("Credenziali non valide!")
    return redirect(url_for('products.index'))

@auth_bp.route('/logout')
def logout():
    session.pop('logged_in', None)
    return redirect(url_for('products.index'))
