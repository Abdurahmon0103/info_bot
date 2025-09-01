from aiogram.types import KeyboardButton, ReplyKeyboardMarkup

dasturlash = ReplyKeyboardMarkup(
    keyboard = [
        [
            KeyboardButton(text="🌐 Web"),
            KeyboardButton(text="📱 Mobile"),
        ],
        [
            KeyboardButton(text="🖥️ Desktop"),
            KeyboardButton(text="🔙 Orqaga")
        ]
    ],
    resize_keyboard=True,
)