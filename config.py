import os

UPLOAD_FOLDER = os.path.join('static', 'uploads')

# Numero WhatsApp del negozio (prefisso 39 + numero, senza + o spazi)
WHATSAPP_NUMBER = "393318791438"


def _segreto(nome, valore_locale):
    """Legge un dato riservato dalle variabili d'ambiente.

    Su Render è obbligatorio; in locale, se manca, si usa un valore di prova.
    """
    valore = os.environ.get(nome)
    if valore:
        return valore
    if os.environ.get("RENDER"):
        raise RuntimeError(
            f"Manca la variabile d'ambiente {nome}: impostala su Render "
            "nel Web Service, sezione Environment."
        )
    return valore_locale


SECRET_KEY = _segreto("SECRET_KEY", "solo-per-prove-in-locale")

# Account unico commerciante
ADMIN_USER = _segreto("ADMIN_USER", "admin")
ADMIN_PASS = _segreto("ADMIN_PASS", "admin")
