from pathlib import Path
import json
import logging
import os

from dotenv import load_dotenv
from telegram import Update
from telegram.ext import Application, CallbackQueryHandler, CommandHandler

from .handlers import callback_handler, help_handler, lang_handler, start_handler

logging.basicConfig(
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger("kitepedia-bot")

BASE_DIR = Path(__file__).resolve().parents[2]
DATA_FILE = BASE_DIR / "data" / "menus.json"


def load_menu_data() -> dict:
    with DATA_FILE.open("r", encoding="utf-8") as f:
        return json.load(f)


def get_token() -> str:
    load_dotenv()
    token = os.getenv("TELEGRAM_BOT_TOKEN", "").strip()
    if not token:
        raise RuntimeError("Missing TELEGRAM_BOT_TOKEN. Configure .env first.")
    return token


def build_app() -> Application:
    token = get_token()
    app = Application.builder().token(token).build()
    app.bot_data["menu_data"] = load_menu_data()

    app.add_handler(CommandHandler("start", start_handler))
    app.add_handler(CommandHandler("help", help_handler))
    app.add_handler(CommandHandler("lang", lang_handler))
    app.add_handler(CallbackQueryHandler(callback_handler))

    return app


def main() -> None:
    app = build_app()
    logger.info("Bot running...")
    app.run_polling(allowed_updates=Update.ALL_TYPES)
