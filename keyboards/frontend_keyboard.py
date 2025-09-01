from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

frontend_keyboard = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(text="📲 Ariza Qoldirish", callback_data="signup"),
            InlineKeyboardButton(text="🔙 Orqaga", callback_data="back")
        ]
    ],
)
