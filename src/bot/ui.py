from telegram import InlineKeyboardButton, InlineKeyboardMarkup


def build_keyboard(buttons: list[dict]) -> InlineKeyboardMarkup:
    rows = []
    for button in buttons:
        rows.append(
            [
                InlineKeyboardButton(
                    text=button["text"],
                    callback_data=button["callback_data"],
                )
            ]
        )
    return InlineKeyboardMarkup(rows)
