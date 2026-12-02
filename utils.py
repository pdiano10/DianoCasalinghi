import os
import time
from werkzeug.utils import secure_filename
from config import UPLOAD_FOLDER

def salva_immagine(file):
    if not file or file.filename == '':
        return None
    filename = secure_filename(file.filename)
    nome_unico = f"{int(time.time())}_{filename}"
    file.save(os.path.join(UPLOAD_FOLDER, nome_unico))
    return nome_unico

def rimuovi_immagine(nome_file):
    if nome_file:
        percorso = os.path.join(UPLOAD_FOLDER, nome_file)
        if os.path.exists(percorso):
            os.remove(percorso)
