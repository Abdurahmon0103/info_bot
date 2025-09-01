from aiogram import Router, F
from aiogram.types import Message, chat_member_updated
from aiogram.types.chat_member import ChatMember
from aiogram.filters import Command
from keyboards.dizayn_keyboard import dizayn
threed_router: Router = Router()
@threed_router.message(F.text == "🧊 3D Dizayn")
async def process_any_message(message: Message):
    await message.reply(
    """
🧩 3D dizayn nima?

3D dizayn (3D design) — bu uch o‘lchamli (uzunlik, kenglik, balandlik) shakllar va obyektlar yaratish san’ati va texnologiyasi.
Ya’ni, rasm yoki grafik oddiy 2D (tekis) emas, balki hajmli, chuqurlikka ega bo‘ladi.

👉 Masalan:

Kompyuter o‘yinlaridagi qahramonlar va dunyo.

Multfilmlardagi (Pixar, Disney) 3D personajlar.

Arxitektura loyihalaridagi uylarning hajmli ko‘rinishi.

Telefon va mashina reklamasidagi 3D modellar.

🔹 3D dizayn asosiy yo‘nalishlari
1️⃣ 3D Modellashtirish (Modeling)

Obyekt yoki qahramonning hajmli shaklini yaratish.

Masalan, odam, mashina, uy, stol modellarini yasash.
🛠️ Dasturlar: Blender, Autodesk Maya, 3ds Max, Cinema 4D.

2️⃣ 3D Animatsiya

Yaratilgan 3D modellarni harakatlantirish.

Multfilm, film yoki o‘yindagi qahramonlar yurishi, gapirishi, yugurishi shu orqali qilinadi.
🛠️ Dasturlar: Blender, Maya.

3️⃣ Rendering

Tayyor 3D modelni haqiqiy ko‘rinishga o‘xshatib chiqarish.

Yorug‘lik, soya, rang, tekstura qo‘shish.
Masalan, uy loyihasini 3D qilib, uni rasmdagi kabi real ko‘rsatish.

4️⃣ Texturing va Shading

Model yuzasiga rang, naqsh, material berish.

Masalan, devorga g‘isht teksturasi, mashinaga metall effekt berish.

5️⃣ Arxitektura va Interior 3D dizayn

Uylarga, binolarga, xonalar ichiga 3D ko‘rinish yaratish.

Mijoz loyihani qurilishdan oldin ko‘rishi mumkin.
    """,)
    await message.answer_video("BAACAgIAAxkBAAIF0Wi1M84kH2kJV5w09DLklAFCOTKSAAIGdAAC_KCpSXGDX7n0-XHuNgQ")

