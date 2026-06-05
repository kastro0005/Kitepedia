from __future__ import annotations

import logging
from typing import Any

from telegram import Update
from telegram.error import BadRequest
from telegram.ext import ContextTypes

from .content import get_user_lang, localize_node, set_user_lang
from .ui import build_keyboard

ROOT_MENU_ID = "menu_raiz"
LANG_MENU_ID = "menu_language"
logger = logging.getLogger("kitepedia-bot")


def get_node(menu_data: dict[str, Any], node_id: str) -> dict[str, Any] | None:
    return menu_data.get(node_id)


async def _send_or_edit(
    update: Update,
    text: str,
    keyboard,
    edit: bool,
) -> None:
    if update.callback_query and edit:
        try:
            await update.callback_query.edit_message_text(text=text, reply_markup=keyboard)
        except BadRequest as exc:
            if "Message is not modified" in str(exc):
                return
            await update.effective_chat.send_message(text=text, reply_markup=keyboard)
        return

    await update.effective_chat.send_message(text=text, reply_markup=keyboard)


async def render_node(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE,
    node_id: str,
    edit: bool,
) -> None:
    menu_data = context.bot_data["menu_data"]
    lang = get_user_lang(context)
    node = get_node(menu_data, node_id)

    if not node:
        logger.warning("Node not found: %s", node_id)
        fallback = get_node(menu_data, ROOT_MENU_ID)
        if not fallback:
            raise RuntimeError("menu_raiz is missing in menus.json")

        localized_fallback = localize_node(fallback, lang)
        unknown_state = {
            "es": "Estado no reconocido. Volviendo a Inicio.\n\n",
            "en": "Unknown state. Returning to Home.\n\n",
        }
        text = unknown_state.get(lang, unknown_state["es"]) + localized_fallback["text"]
        keyboard = build_keyboard(localized_fallback["buttons"])
        await _send_or_edit(update, text, keyboard, edit)
        return

    localized = localize_node(node, lang)
    keyboard = build_keyboard(localized["buttons"])
    await _send_or_edit(update, localized["text"], keyboard, edit)


async def start_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await render_node(update, context, ROOT_MENU_ID, edit=False)


async def help_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    lang = get_user_lang(context)
    if lang == "en":
        help_text = (
            "Use /start to open the technical menu.\n"
            "Use /lang es or /lang en to change language."
        )
    else:
        help_text = (
            "Usa /start para abrir el menu tecnico.\n"
            "Usa /lang es o /lang en para cambiar idioma."
        )
    await update.effective_chat.send_message(help_text)


async def lang_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    requested = context.args[0] if context.args else ""
    lang = set_user_lang(context, requested)

    msg = {
        "es": "Idioma actualizado a Espanol.",
        "en": "Language changed to English.",
    }
    await update.effective_chat.send_message(msg.get(lang, msg["es"]))
    await render_node(update, context, ROOT_MENU_ID, edit=False)


async def callback_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    query = update.callback_query
    await query.answer()

    if query.data == "menu_lang":
        await render_node(update, context, LANG_MENU_ID, edit=True)
        return

    if query.data == "set_lang_es":
        set_user_lang(context, "es")
        await render_node(update, context, ROOT_MENU_ID, edit=True)
        return

    if query.data == "set_lang_en":
        set_user_lang(context, "en")
        await render_node(update, context, ROOT_MENU_ID, edit=True)
        return

    await render_node(update, context, query.data, edit=True)
