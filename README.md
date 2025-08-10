# Check-up Webhook (Render için hazır)

Bu mini proje, Twilio WhatsApp'tan gelen mesajları almak içindir.

## Kullanım (çok kısa)
1) Bu klasörü GitHub'a yükle (yeni repo aç: `checkup-webhook`).
2) https://render.com → New → Web Service → GitHub repo'nu seç.
3) **Start Command**: `uvicorn app_api:api --host 0.0.0.0 --port $PORT`
4) **Environment** (Render'da) içine bilgileri ekle:
   - `TWILIO_ACCOUNT_SID = AC...`
   - `TWILIO_AUTH_TOKEN = ...`
   - `TWILIO_WHATSAPP_FROM = whatsapp:+14155238886` (Sandbox ise)
5) Render yayına alınca verdiği URL'yi Twilio WhatsApp **Webhook** (When a message comes in) alanına yaz:
