from io import BytesIO
from database import get_db_connection
from utils import salva_immagine, rimuovi_immagine
from config import UPLOAD_FOLDER
from flask import Blueprint, render_template, request, redirect, url_for, session, send_file, send_from_directory, abort

products_bp = Blueprint('products', __name__)

@products_bp.route('/')
def index():
    conn = get_db_connection()
    prodotti = conn.execute('SELECT * FROM prodotti ORDER BY id DESC').fetchall()
    conn.close()
    return render_template(
        'index.html', prodotti=prodotti)

@products_bp.route('/prodotto/<int:id>')
def visualizza_prodotto(id):
    conn = get_db_connection()
    prodotto = conn.execute('SELECT * FROM prodotti WHERE id = ?', (id,)).fetchone()
    conn.close()
    if prodotto is None :
        abort(404)
    return render_template('prodotto.html', p=prodotto)

@products_bp.route('/immagini/<nome>')
def immagine(nome):
    conn = get_db_connection()
    riga = conn.execute('SELECT dati FROM immagini WHERE nome = ?', (nome,)).fetchone()
    conn.close()
    if riga:
        return send_file(BytesIO(riga['dati']), download_name=nome, max_age=86400)
    # Foto caricate prima che le immagini passassero nel database
    return send_from_directory(UPLOAD_FOLDER, nome)

@products_bp.route('/salva_prodotto', methods=['POST'])
def salva_prodotto():
    if not session.get('logged_in'):
        return redirect(url_for('products.index'))

    prod_id = request.form.get('product_id')
    nome = request.form.get('nome')
    descrizione = request.form.get('descrizione')
    prezzo = float(request.form.get('prezzo'))
    quantita = int(request.form.get('quantita'))

    conn = get_db_connection()
    nome_file = salva_immagine(conn, request.files.get('immagine'))

    if prod_id:  # Modifica
        if nome_file:
            vecchio = conn.execute('SELECT immagine FROM prodotti WHERE id = ?', (prod_id,)).fetchone()
            if vecchio:
                rimuovi_immagine(conn, vecchio['immagine'])
            conn.execute('UPDATE prodotti SET nome=?, descrizione=?, prezzo=?, quantita=?, immagine=? WHERE id=?',
                         (nome, descrizione, prezzo, quantita, nome_file, prod_id))
        else:
            conn.execute('UPDATE prodotti SET nome=?, descrizione=?, prezzo=?, quantita=? WHERE id=?',
                         (nome, descrizione, prezzo, quantita, prod_id))
    else:  # Nuovo inserimento
        conn.execute('INSERT INTO prodotti (nome, descrizione, prezzo, quantita, immagine) VALUES (?, ?, ?, ?, ?)',
                     (nome, descrizione, prezzo, quantita, nome_file))

    conn.commit()
    conn.close()
    return redirect(url_for('products.index'))

@products_bp.route('/elimina/<int:id>', methods=['POST'])
def elimina_prodotto(id):
    if not session.get('logged_in'):
        return redirect(url_for('products.index'))

    conn = get_db_connection()
    prodotto = conn.execute('SELECT immagine FROM prodotti WHERE id = ?', (id,)).fetchone()
    if prodotto:
        rimuovi_immagine(conn, prodotto['immagine'])

    conn.execute('DELETE FROM prodotti WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    return redirect(url_for('products.index'))
