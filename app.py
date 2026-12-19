import os
from flask import Flask, session
from config import SECRET_KEY, UPLOAD_FOLDER, WHATSAPP_NUMBER
from database import init_db
from routes.auth import auth_bp
from routes.products import products_bp

app = Flask(__name__)
app.secret_key = SECRET_KEY

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
init_db()

# Rende il numero WhatsApp disponibile ovunque (inclusa la navbar)
@app.context_processor
def inject_globals():
    return dict(
        whatsapp_number=WHATSAPP_NUMBER,
        logged_in=session.get('logged_in', False)
    )

# Registrazione dei moduli
app.register_blueprint(auth_bp)
app.register_blueprint(products_bp)

if __name__ == '__main__':
    app.run(debug=False)
