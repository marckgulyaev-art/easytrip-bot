import os
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("BOT_TOKEN")
if not TOKEN:
    raise ValueError("Не найден BOT_TOKEN")

# Для запуска Telegram-бота нужны только BOT_TOKEN и адрес Mini App.
MINI_APP_URL = os.getenv("MINI_APP_URL", "").strip()

# Необязательные настройки оставлены для совместимости со старыми модулями.
TRAVELPAYOUTS_TOKEN = os.getenv("TRAVELPAYOUTS_TOKEN")
TRAVELPAYOUTS_MARKER = os.getenv("TRAVELPAYOUTS_MARKER")
