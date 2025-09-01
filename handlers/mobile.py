from aiogram import Router, F
from aiogram.types import Message, chat_member_updated
from aiogram.types.chat_member import ChatMember
from aiogram.filters import Command
mobile_router: Router = Router()
@mobile_router.message(F.text == "📱 Mobile")
async def process_any_message(message: Message):
    await message.reply(
    """
    🔹 Mobil dasturlashning ikki asosiy turi:

Native dasturlash (faqat bitta platforma uchun yoziladi):

Android → Java yoki Kotlin bilan yoziladi.

iOS (iPhone) → Swift yoki Objective-C bilan yoziladi.
➡️ Afzalligi: tez ishlaydi, qurilmaning barcha imkoniyatlaridan foydalanadi.
➡️ Kamchiligi: har bir platforma uchun alohida kod yozish kerak.

Cross-platform (kross-platforma) dasturlash (bitta kod Android va iOS-da ishlaydi):

Flutter (Dart tili) → eng mashhur, tez, ko‘p ishlatiladi.

React Native (JavaScript/TypeScript) → Facebook ishlab chiqqan, juda keng qo‘llaniladi.

Kivy (Python) → Python orqali mobil ilovalar va o‘yinlar yaratish mumkin.

Unity (C#) → asosan o‘yinlar uchun.
➡️ Afzalligi: bitta kod ikkala platformada ham ishlaydi.
➡️ Kamchiligi: ba’zan native kabi tez ishlamaydi.

🔹 Mobil dasturlar turlari

Oddiy ilovalar (masalan, kalkulyator, eslatmalar).

Biznes ilovalari (bank dasturi, do‘kon, xizmatlar).

O‘yinlar (2D va 3D).

Ijtimoiy tarmoq ilovalari (chat, video, forumlar).

Xizmat ilovalari (Uber, Yandex Go, Google Maps).

🔹 Mobil dasturlash uchun kerakli bilimlar

Frontend / UI dizayn → foydalanuvchi ko‘radigan interfeys (tugmalar, menyu, formalar).

Backend → server tomoni (ma’lumotlar bazasi, API).

Ma’lumotlar bazasi → SQLite, Firebase, MySQL va h.k.

API bilan ishlash → masalan, ob-havo ilovasi tashqi ma’lumotlardan foydalanadi.

Platforma imkoniyatlari → kamera, GPS, mikrofon, Bluetooth.
<b>Pastdagi videoda dasturlash xaqqida to'liq tushuntirilgan 👇</b>
    """
    )
    await message.answer_video("BAACAgIAAxkBAAIFdGi1JxiWDNZPLms3BvoxC9wODbAqAAIDcwAC_KCpSeciGSqA86fmNgQ")
