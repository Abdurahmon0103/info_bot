from aiogram import Router, F
from aiogram.types import Message, chat_member_updated
from aiogram.types.chat_member import ChatMember
from aiogram.filters import Command
from keyboards.frontend_keyboard import frontend_keyboard
frontend_router: Router = Router()
@frontend_router.message(F.text == "🚀 FrontEnd")
async def process_any_message(message: Message):
    await message.reply(
    """
    Frontend (oldingi qismi) — bu foydalanuvchi ko‘radigan va ishlatadigan
dastur yoki veb-saytning qismi hisoblanadi. Frontend asosan brauzerda
ishlaydi va foydalanuvchi bilan to‘g‘ridan-to‘g‘ri muloqot qilish
imkonini beradi.

Frontendning asosiy vazifasi — ma’lumotlarni foydalanuvchiga qulay,
tushunarli va chiroyli ko‘rinishda taqdim etishdir.

------------------------------------------------------------------------

Frontendda ishlatiladigan asosiy texnologiyalar:

1.  HTML (HyperText Markup Language)
    Veb-sahifalarning asosiy strukturasi va skeletini yaratadi. Matn,
    rasm, link va boshqa elementlarni joylashtirish uchun ishlatiladi.

2.  CSS (Cascading Style Sheets)
    HTML elementlarini bezash uchun ishlatiladi. Rangi, joylashuvi,
    shriftlari va animatsiyalari CSS orqali boshqariladi.

3.  JavaScript (JS)
    Sahifaga dinamiklik qo‘shadi. Masalan, tugmani bosganda oynani
    ochish, sahifada hisob-kitob qilish yoki animatsiya yaratish.

------------------------------------------------------------------------

Frontend Framework va Kutubxonalar:

Frontendni tez va samarali ishlab chiqish uchun maxsus framework va
kutubxonalar qo‘llaniladi:

-   React.js – Komponentlarga asoslangan kutubxona, juda mashhur.
-   Vue.js – Oson va moslashuvchan framework.
-   Angular – Katta va murakkab loyihalar uchun qulay framework.
-   Bootstrap / TailwindCSS – Dizayn va tayyor UI elementlari uchun.

------------------------------------------------------------------------

Frontend Dasturchi Vazifalari:

-   Dizayn (UI/UX)ni kodga aylantirish.
-   Saytni turli qurilmalarda (kompyuter, planshet, telefon)
    moslashuvchan qilish (Responsive design).
-   API orqali backenddan keladigan ma’lumotlarni foydalanuvchiga
    ko‘rsatish.
-   Tezkor va qulay interfeys yaratish.

------------------------------------------------------------------------

Frontend Dasturchi Bo‘lish Uchun Bilish Kerak Bo‘lganlari:

1.  HTML, CSS, JavaScript – asosiy poydevor.
2.  Frameworklardan bittasini (React, Vue yoki Angular).
3.  Git va GitHub bilan ishlash.
4.  Figma yoki boshqa dizayn vositalarini tushunish.
5.  Responsive Design va Cross-Browser muvofiqligi.

------------------------------------------------------------------------

Xulosa:

Frontend dasturchi — foydalanuvchi ko‘radigan barcha interfeysni
yaratadigan mutaxassis.
Uning vazifasi nafaqat chiroyli dizayn qilish, balki uni tezkor, qulay
va interaktiv qilishdir.
<b>Pastdagi videoda dasturlash xaqqida to'liq tushuntirilgan 👇</b>
    """,
    reply_markup=frontend_keyboard)
    await message.answer_video("BAACAgIAAxkBAAIFTWi1JAFvcMuv3xYQzSdqdRtKAmmaAAJOggACGoeYSUKL1i_i7JucNgQ")

