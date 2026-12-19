import os
import time
from flask import Blueprint, request, redirect, url_for, session, flash
from config import ADMIN_USER, ADMIN_PASS
from database import get_db_connection

auth_bp = Blueprint('auth', __name__)

DURATA_BLOCCO = 15 * 60  # secondi
MAX_TENTATIVI_IP = 5
# Limite complessivo, contro chi prova da molti indirizzi diversi
MAX_TENTATIVI_TOTALI = 50

def indirizzo_visitatore():
    # Su Render remote_addr è quello del proxy: il vero indirizzo è nelle intestazioni
    if os.environ.get('RENDER'):
        ip = (request.headers.get('CF-Connecting-IP')
              or request.headers.get('X-Forwarded-For', '').split(',')[0].strip())
        if ip:
            return ip
    return request.remote_addr or 'sconosciuto'

def troppi_tentativi(conn, ip):
    conn.execute('DELETE FROM tentativi_accesso WHERE momento < ?', (time.time() - DURATA_BLOCCO,))
    conn.commit()
    totali = conn.execute('SELECT COUNT(*) AS n FROM tentativi_accesso').fetchone()['n']
    da_ip = conn.execute('SELECT COUNT(*) AS n FROM tentativi_accesso WHERE ip = ?', (ip,)).fetchone()['n']
    return da_ip >= MAX_TENTATIVI_IP or totali >= MAX_TENTATIVI_TOTALI

@auth_bp.route('/login', methods=['POST'])
def login():
    username = request.form.get('username')
    password = request.form.get('password')
    ip = indirizzo_visitatore()

    conn = get_db_connection()
    if troppi_tentativi(conn, ip):
        flash("Troppi tentativi di accesso. Riprova tra 15 minuti.")
    elif username == ADMIN_USER and password == ADMIN_PASS:
        conn.execute('DELETE FROM tentativi_accesso WHERE ip = ?', (ip,))
        session['logged_in'] = True
    else:
        conn.execute('INSERT INTO tentativi_accesso (ip, momento) VALUES (?, ?)', (ip, time.time()))
        flash("Credenziali non valide!")
    conn.commit()
    conn.close()
    return redirect(url_for('products.index'))

@auth_bp.route('/logout')
def logout():
    session.pop('logged_in', None)
    return redirect(url_for('products.index'))
