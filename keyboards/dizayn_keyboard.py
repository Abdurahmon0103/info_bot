from aiogram.types import KeyboardButton, ReplyKeyboardMarkup

dizayn = ReplyKeyboardMarkup(
    keyboard = [
        [
            KeyboardButton(text="🌐 Web Dizayn"),
            KeyboardButton(text="🪄 Animatsiyalar")
        ],
        [
            KeyboardButton(text="🧊 3D Dizayn"),
            KeyboardButton(text="🔙 Orqaga")
        ]
    ],
    resize_keyboard=True,
)