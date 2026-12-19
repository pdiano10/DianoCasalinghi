import os
import time
from werkzeug.utils import secure_filename
from config import UPLOAD_FOLDER

def salva_immagine(conn, file):
    if not file or file.filename == '':
        return None
    filename = secure_filename(file.filename)
    nome_unico = f"{time.time_ns()}_{filename}"
    conn.execute('INSERT INTO immagini (nome, dati) VALUES (?, ?)', (nome_unico, file.read()))
    return nome_unico

def rimuovi_immagine(conn, nome_file):
    if nome_file:
        conn.execute('DELETE FROM immagini WHERE nome = ?', (nome_file,))
        # Foto caricate prima che le immagini passassero nel database
        percorso = os.path.join(UPLOAD_FOLDER, nome_file)
        if os.path.exists(percorso):
            os.remove(percorso)
