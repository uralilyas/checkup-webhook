from fastapi import FastAPI, Form
from fastapi.responses import PlainTextResponse
from twilio.twiml.messaging_response import MessagingResponse
import sqlite3
from datetime import datetime
import os

# --- Ortam değişkenleri (Render'da Environment bölümüne eklenecek) ---
TWILIO_ACCOUNT_SID = os.getenv("TWILIO_ACCOUNT_SID", "")
TWILIO_AUTH_TOKEN = os.getenv("TWILIO_AUTH_TOKEN", "")
TWILIO_WHATSAPP_FROM = os.getenv("TWILIO_WHATSAPP_FROM", "whatsapp:+14155238886")

DB_PATH = "checkup.db"

def db_connect():
    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn

def db_query(sql, params=(), fetchone=False, commit=False):
    conn = db_connect()
    cur = conn.cursor()
    cur.execute(sql, params)
    if commit:
        conn.commit()
    if fetchone:
        row = cur.fetchone()
        conn.close()
        return row
    rows = cur.fetchall()
    conn.close()
    return rows

def insert_message(direction, sender, receiver, body):
    at = datetime.now().isoformat(timespec="seconds")
    db_query(
        "CREATE TABLE IF NOT EXISTS messages (id INTEGER PRIMARY KEY AUTOINCREMENT, direction TEXT, sender TEXT, receiver TEXT, body TEXT, at TEXT)"
    )
    db_query(
        "INSERT INTO messages(direction, sender, receiver, body, at) VALUES(?,?,?,?,?)",
        (direction, sender, receiver, body, at),
        commit=True
    )

api = FastAPI(title="Check-up WhatsApp Webhook (Render)")

@api.get("/")
def root():
    return {"ok": True, "service": "webhook", "status": "up"}

@api.post("/twilio/whatsapp")
async def twilio_webhook(
    Body: str = Form(...),
    From: str = Form(...),
    To: str = Form(...)
):
    sender = From.replace("whatsapp:", "")
    receiver = To.replace("whatsapp:", "")
    body = (Body or "").strip()

    # Mesajı DB'ye kaydet
    insert_message("inbound", sender, receiver, body)

    # Basit otomatik yanıt
    resp = MessagingResponse()
    resp.message("Mesajınız alındı. Teşekkürler.")
    return PlainTextResponse(str(resp), media_type="application/xml")
