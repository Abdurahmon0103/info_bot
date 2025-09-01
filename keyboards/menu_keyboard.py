from aiogram.types import KeyboardButton, ReplyKeyboardMarkup

menu = ReplyKeyboardMarkup(
      keyboard = [
        [
            KeyboardButton(text="📚 Kurslar"),
            KeyboardButton(text="☎️ Aloqa"),
        ],
        [
            KeyboardButton(text="💡 Foydali manbalar")
        ]
    ],
    resize_keyboard=True,
)
  