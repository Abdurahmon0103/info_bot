from aiogram import Router, F
from aiogram.types import Message, chat_member_updated
from aiogram.types.chat_member import ChatMember
from aiogram.filters import Command
from keyboards.menu_keyboard import menu
start_router: Router = Router()
@start_router.message(Command("start"))
async def process_any_message(message: Message):
    await message.reply(f"Assalomu alaykum {message.from_user.first_name}! Menudan o'zingizga kerakli bo'limni tanlang.", reply_markup=menu)

