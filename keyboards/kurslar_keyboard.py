from aiogram.types import KeyboardButton, ReplyKeyboardMarkup

kurs = ReplyKeyboardMarkup(
    keyboard = [
        [
            KeyboardButton(text="💻 Dasturlash"),
            KeyboardButton(text="🎨 Grafik dizayn"),
        ],
        [
            KeyboardButton(text="🏠 Bosh sahifa")
        ]
    ],
    resize_keyboard=True,
)