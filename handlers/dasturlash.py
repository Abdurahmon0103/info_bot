from aiogram import Router, F
from aiogram.types import Message, chat_member_updated
from aiogram.types.chat_member import ChatMember
from aiogram.filters import Command
from keyboards.dasturlash_keyboard import dasturlash
dasturlash_router: Router = Router()
@dasturlash_router.message(F.text == "💻 Dasturlash")
async def process_any_message(message: Message):
    await message.reply("""
    🔹 Dasturlash turlari (asosiy yo‘nalishlari):

        🌍 Web dasturlash

        Internetda ishlaydigan sayt va web-ilovalarni yaratish.

        Masalan: Google, YouTube, Facebook.

        Texnologiyalar: HTML, CSS, JavaScript, PHP, Python (Django, Flask), Node.js, Vue, React, Angular.

        📱 Mobil dasturlash

        Telefon va planshet uchun ilovalar yozish.

        Masalan: Telegram, Instagram, TikTok ilovalari.

        Texnologiyalar: Java/Kotlin (Android), Swift (iOS), Flutter, React Native.

        💻 Desktop dasturlash

        Kompyuterda ishlaydigan dasturlar yaratish.

        Masalan: Word, Photoshop, Telegram Desktop.

        Texnologiyalar: C#, Java, Python (Tkinter, PyQt), C++.
        <b>Pastdagi videoda dasturlash xaqqida to'liq tushuntirilgan 👇</b>
    """, reply_markup=dasturlash)
    await message.answer_video("BAACAgIAAxkBAAIFPGi1IVpfQo3b2gABw5Ne2KrIxzQrhwAC3HIAAvygqUmIYfcS7sdubTYE")
