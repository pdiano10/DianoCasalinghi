import sqlite3

DB_NAME = "catalogo.db"

def get_db_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db_connection()
    conn.execute('''
        CREATE TABLE IF NOT EXISTS prodotti (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            descrizione TEXT NOT NULL,
            prezzo REAL NOT NULL,
            quantita INTEGER NOT NULL,
            immagine TEXT
        )
    ''')
    conn.commit()
    conn.close()
