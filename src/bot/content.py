from __future__ import annotations

from typing import Any

DEFAULT_LANG = "es"
SUPPORTED_LANGS = {"es", "en"}


def normalize_lang(raw: str | None) -> str:
    if not raw:
        return DEFAULT_LANG
    value = raw.strip().lower()
    if value in SUPPORTED_LANGS:
        return value
    return DEFAULT_LANG


def get_user_lang(context: Any) -> str:
    return normalize_lang(context.user_data.get("lang"))


def set_user_lang(context: Any, lang: str) -> str:
    normalized = normalize_lang(lang)
    context.user_data["lang"] = normalized
    return normalized


def text_for_lang(value: Any, lang: str) -> str:
    if isinstance(value, str):
        return value
    if isinstance(value, dict):
        return value.get(lang) or value.get(DEFAULT_LANG) or ""
    return ""


def localize_node(node: dict[str, Any], lang: str) -> dict[str, Any]:
    buttons = []
    for button in node.get("buttons", []):
        buttons.append(
            {
                "text": text_for_lang(button.get("text", ""), lang),
                "callback_data": button["callback_data"],
            }
        )

    return {
        "text": text_for_lang(node.get("text", ""), lang),
        "buttons": buttons,
    }
