from aiogram import Router, F
from aiogram.types import Message, chat_member_updated
from aiogram.types.chat_member import ChatMember
from aiogram.filters import Command
from keyboards.dizayn_keyboard import dizayn
animation_router: Router = Router()
@animation_router.message(F.text == "🪄 Animatsiyalar")
async def process_any_message(message: Message):
    await message.reply(
    """
Tushuncha

Motion design — bu grafik dizayn elementlarini (matn, tasvir, ikonka va boshqalar) harakatga keltirib, vizual kontentni jonlantiradi. Ya’ni, bu — dvsaynga harakat qo‘shish san’ati.
Vikipediya
+1
Hatchwise

Grafik dizayn stsenariysiz statik ko‘rinish bilan cheklansa, motion design dinamik ko‘rinishga ega — bu animatsiya bilan estetik va mantiqiy interaktivlikni uyg‘unlashtiradi.
Hatchwise
AND Academy

Farqi va maqsadi

“Animation” — ko‘proq hikoya, xarakter yoki filmga asoslangan ishlar; “Motion design” esa — brend, marketing, infografika, UX elementlarini harakatlantirishga yo‘naltirilgan.
Reddit
+1
Hatchwise

Ushbu yo‘nalishda ishlatiladigan uslublar: kinetic typography (harakatlanuvchi matn), infografika animatsiyasi, logo animatsiyalari, veb interaktiv animatsiyalar va boshqalar.
Vikipediya
+1
Webbook Studio

Foydalanish sohalari

Motion design quyidagi sohalarda keng qo‘llaniladi:

Film va televidenie kirish sahnalari (title sequences)

Reklama va marketing video bannerlar

Yangiliklar kanallaridagi vizual taqdimotlar

Ijtimoiy tarmoqlarda qisqa harakatli kontentlar

Veb-sahifalardagi interaktiv UI elementlar va infografikalar
adobe.com
Vikipediya
Webbook Studio

Asosiy dasturlar

Adobe After Effects — eng ommabop va kuchli vosita bo‘lib, motion graphics va animatsiyalar yaratishda keng ishlatiladi.
Vikipediya
+1

Boshqa dasturlar: Apple Motion, Blender, Cinema 4D, Adobe Animate, Max/MSP, va boshqalar.
    """,)
    await message.answer_video("BAACAgIAAxkBAAIFy2i1MxPJgzJqlYOLrETe_3Gw-Ni9AAL-cwAC_KCpSXsbUKuMQT7gNgQ")

