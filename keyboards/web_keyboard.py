from aiogram.types import KeyboardButton, ReplyKeyboardMarkup

web = ReplyKeyboardMarkup(
    keyboard = [
        [
            KeyboardButton(text="🚀 FrontEnd"),
            KeyboardButton(text="⚙️ BackEnd"),
        ],
        [
            KeyboardButton(text="🔙 Orqaga")
        ]
    ],
    resize_keyboard=True,
)