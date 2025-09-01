from aiogram import Router, F
from aiogram.types import Message, chat_member_updated
from aiogram.types.chat_member import ChatMember
from aiogram.filters import Command
from keyboards.dizayn_keyboard import dizayn
webd_router: Router = Router()
@webd_router.message(F.text == "🌐 Web Dizayn")
async def process_any_message(message: Message):
    await message.reply(
    """
   🌐 Web dizayn nima?

Web dizayn — bu saytlarning tashqi ko‘rinishi va foydalanuvchiga qulayligini yaratish sohasi.
Ya’ni, saytning ranglari, shriftlari, tugmalari, rasmlari, joylashuvi — hammasi web dizaynga kiradi.

Masalan:

Google, YouTube, Facebook, Instagramning ko‘rinishi — bu web dizayn natijasi.

🔹 Web dizayn asosiy bo‘limlari
1️⃣ UI dizayn (User Interface – foydalanuvchi interfeysi)

👉 Bu saytning ko‘rinadigan qismi – foydalanuvchi tugmani ko‘radi, matn o‘qiydi, rasmni ko‘radi.

Rang tanlash (color palette).

Shriftlar (typography).

Tugmalar va menyu dizayni.

Banner va rasmlar.

Adaptiv dizayn (desktop va telefon uchun qulay).

🛠️ Asboblar: Figma, Adobe XD, Sketch, Photoshop.

2️⃣ UX dizayn (User Experience – foydalanuvchi tajribasi)

👉 Bu saytning qulayligi va ishlash mantiqi.
Frontend dasturlash kabi, bu joyda sayt qanday ishlashi, tugmalar qanday joylashishi muhim.

Saytda tez yo‘l topish (navigatsiya).

Qidiruv oynasi va menyu tartibi.

Ro‘yxatdan o‘tish yoki mahsulot sotib olish jarayoni qulay bo‘lishi.

Tugmalarni foydalanuvchi tez topa olishi.

🛠️ Asboblar: Figma (wireframe va prototip qilish), InVision, Miro.

3️⃣ Responsive (moslashuvchan) dizayn

👉 Sayt kompyuter, planshet, telefon ekranida to‘g‘ri ko‘rinishi kerak.
Web dizaynning muhim qismi shunda.

Masalan: YouTube’da videoni kompyuterda keng ekran, telefonda esa kichik oynada ko‘rish.

4️⃣ Grafik elementlar

👉 Saytni chiroyli qilish uchun ishlatiladigan vizual elementlar:

Ikonkalar

Logotip

Illyustratsiya

Bannerlar

🔹 Web dizaynerning vazifalari

Saytning maketini (chizmasini) yaratish.

UI/UX qulayligini ta’minlash.

Rasm, rang va shrift uyg‘unligini belgilash.

Dizaynni frontend dasturchiga topshirish.
    """,)
    await message.answer_video("BAACAgIAAxkBAAIFwGi1MbMcgbwiAnLR3VqqFmWiKGmuAALqcwAC_KCpSQ7WiKuNcC5-NgQ")

