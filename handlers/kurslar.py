from aiogram import Router, F
from aiogram.types import Message, chat_member_updated
from aiogram.types.chat_member import ChatMember
from aiogram.filters import Command
from keyboards.kurslar_keyboard import kurs
kurslar_router: Router = Router()
@kurslar_router.message(F.text == "📚 Kurslar")
async def process_any_message(message: Message):
    await message.reply("Ozingizga kerakli kursni tanlang", reply_markup=kurs)

