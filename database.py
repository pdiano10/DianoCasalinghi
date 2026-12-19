import os
import sqlite3

# Su Render i dati vanno nel database PostgreSQL indicato da DATABASE_URL.
# In locale, se DATABASE_URL non c'è, si usa il file SQLite catalogo.db.
DATABASE_URL = os.environ.get("DATABASE_URL")
DB_NAME = "catalogo.db"

if os.environ.get("RENDER") and not DATABASE_URL:
    raise RuntimeError(
        "Manca la variabile d'ambiente DATABASE_URL: senza, i prodotti "
        "andrebbero persi a ogni riavvio. Impostala su Render nel Web Service, "
        "sezione Environment, con l'Internal Database URL del database."
    )

if DATABASE_URL:
    import psycopg
    from psycopg.rows import dict_row


class ConnessionePostgres:
    """Permette di usare le stesse query (con i '?') di SQLite."""

    def __init__(self):
        self._conn = psycopg.connect(DATABASE_URL, row_factory=dict_row)

    def execute(self, sql, parametri=()):
        return self._conn.execute(sql.replace('?', '%s'), parametri)

    def commit(self):
        self._conn.commit()

    def close(self):
        self._conn.close()


def get_db_connection():
    if DATABASE_URL:
        return ConnessionePostgres()
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_db_connection()
    if DATABASE_URL:
        # Evita conflitti se più processi si avviano insieme
        conn.execute('SELECT pg_advisory_xact_lock(1)')
        tipo_id, tipo_prezzo, tipo_dati = 'SERIAL PRIMARY KEY', 'DOUBLE PRECISION', 'BYTEA'
    else:
        tipo_id, tipo_prezzo, tipo_dati = 'INTEGER PRIMARY KEY AUTOINCREMENT', 'REAL', 'BLOB'

    conn.execute(f'''
        CREATE TABLE IF NOT EXISTS prodotti (
            id {tipo_id},
            nome TEXT NOT NULL,
            descrizione TEXT NOT NULL,
            prezzo {tipo_prezzo} NOT NULL,
            quantita INTEGER NOT NULL,
            immagine TEXT
        )
    ''')
    # Le foto stanno nel database: i file salvati sul disco di Render si perdono
    conn.execute(f'''
        CREATE TABLE IF NOT EXISTS immagini (
            nome TEXT PRIMARY KEY,
            dati {tipo_dati} NOT NULL
        )
    ''')
    # Accessi falliti recenti, per limitare i tentativi
    conn.execute('''
        CREATE TABLE IF NOT EXISTS tentativi_accesso (
            ip TEXT NOT NULL,
            momento DOUBLE PRECISION NOT NULL
        )
    ''')
    conn.commit()
    conn.close()
