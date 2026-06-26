# alerta_telegram.py
# Envia alerta con foto al supervisor por Telegram

import os
import requests
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("TOKEN_TELEGRAM")
CHAT_ID = os.getenv("CHAT_ID")

def enviar_alerta(ruta_foto, infracciones):
    texto = "⚠️ ALERTA EPP — Deteccion MIA\n"
    texto += f"Infracciones detectadas: {', '.join(infracciones)}"

    url = f"https://api.telegram.org/bot{TOKEN}/sendPhoto"
    with open(ruta_foto, "rb") as foto:
        requests.post(url, data={"chat_id": CHAT_ID, "caption": texto},
                      files={"photo": foto})
    print("Alerta enviada por Telegram")