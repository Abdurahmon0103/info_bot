from aiogram import Router, F
from aiogram.types import Message, chat_member_updated
from aiogram.types.chat_member import ChatMember
from aiogram.filters import Command
from keyboards.dizayn_keyboard import dizayn
dizayn_router: Router = Router()
@dizayn_router.message(F.text == "🎨 Grafik dizayn")
async def process_any_message(message: Message):
    await message.reply(
    """
    🔹 Dizaynerlik nima?
    Dizaynerlik — bu g‘oya yoki ma’lumotni chiroyli, tushunarli va foydali shaklda ko‘rsatish san’ati. Ya’ni, oddiy narsani ham odamga qulay va estetik qilib ko‘rsatish.
    🔹 Dizaynerlik turlari
    1.Grafik dizayn 🎨 – Logo, banner, vizitka, poster, reklama va boshqa grafik materiallar.
    2.UI/UX dizayn 📱💻 – Sayt, mobil ilova, dastur interfeysi (foydalanuvchi qanday ko‘radi va ishlatadi).
    3.Web dizayn 🌐 – Veb-sahifalarning ko‘rinishi va strukturasini yaratish.
    4.Motion dizayn 🪄 – Animatsiya va video dizayn (intro/outro, reklama roliklar).
    5.3D dizayn 🧊 – 3D modellash, o‘yinlar, arxitektura, animatsiya.
    """, reply_markup=dizayn)
    await message.answer_video("BAACAgIAAxkBAAIFn2i1KpC4UZ_MNWior6kvWsQuXHSMAAJGcwAC_KCpSYH-yNQsSEcrNgQ")

