from aiogram import Router, F
from aiogram.types import Message, chat_member_updated
from aiogram.types.chat_member import ChatMember
from aiogram.filters import Command
from keyboards.web_keyboard import web
web_router: Router = Router()
@web_router.message(F.text == "🌐 Web")
async def process_any_message(message: Message):
    await message.reply(
        """
🚀 Frontend (old tomon)

Bu foydalanuvchi ko‘radigan va ishlatadigan qismi.

Masalan: web-saytda tugmalar, ranglar, dizayn, ro‘yxatlar, formalar, rasmlar – bularning hammasi frontend.

Texnologiyalar:

HTML → saytning tuzilishi.

CSS → dizayn va bezak.

JavaScript → saytni interaktiv (jonli) qilish.

Frameworklar → React, Vue, Angular.

Oddiy misol: Siz YouTube’da video tugmasini bosganingizda, tugmaning ko‘rinishi frontendda ishlaydi.

⚙️ Backend (orqa tomon)

Bu foydalanuvchi ko‘rmaydigan, lekin dastur ichida ishlaydigan qismi.

Backend – ma’lumotlarni saqlash, foydalanuvchini boshqarish, xavfsizlik, hisoblash kabi ishlarni qiladi.

Texnologiyalar:

Python (Django, Flask, FastAPI)

Node.js

PHP (Laravel)

Java (Spring Boot)

Databaselar: MySQL, PostgreSQL, MongoDB.

Oddiy misol: YouTube’da videoni bosganingizda, backend serverdan video faylni olib kelib, sizga chiqaradi.
<b>Pastdagi videoda dasturlash xaqqida to'liq tushuntirilgan 👇</b>
        """, reply_markup=web)
    await message.answer_video("BAACAgIAAxkBAAIFS2i1I37vmp44_UPtK4o_BvbRihXoAAL0cgAC_KCpSXWhLdmijqt_NgQ")

