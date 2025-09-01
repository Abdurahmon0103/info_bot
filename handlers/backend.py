from aiogram import Router, F
from aiogram.types import Message, chat_member_updated
from aiogram.types.chat_member import ChatMember
from aiogram.filters import Command
back_router: Router = Router()
@back_router.message(F.text == "⚙️ BackEnd")
async def process_any_message(message: Message):
    await message.reply(
    """
   Backend (orqa qismi) — bu foydalanuvchi ko‘ra olmaydigan, lekin dastur
yoki veb-saytning ishlashini ta’minlaydigan qismdir. Backend serverda
ishlaydi va foydalanuvchi yuborgan so‘rovlarni qayta ishlaydi.

Backendning asosiy vazifasi — ma’lumotlarni saqlash, qayta ishlash va
frontendga jo‘natishdir.

------------------------------------------------------------------------

Backendda ishlatiladigan asosiy texnologiyalar:

1.  Dasturlash tillari:
    -   JavaScript (Node.js)
    -   Python (Django, Flask, FastAPI)
    -   PHP (Laravel, CodeIgniter)
    -   Java (Spring Boot)
    -   C# (ASP.NET Core)
    -   Go, Ruby, Rust va boshqalar
2.  Ma’lumotlar bazasi (Database):
    -   Relational DB (SQL): MySQL, PostgreSQL, Oracle
    -   NoSQL DB: MongoDB, Redis, Firebase
3.  Serverlar va hosting:
    Backend kodlari serverlarda ishlaydi. Masalan: Apache, Nginx,
    Express.js serveri.
    Shuningdek, cloud xizmatlar (AWS, Google Cloud, Azure) ham
    ishlatiladi.

------------------------------------------------------------------------

Backend Framework va Kutubxonalar:

-   Express.js – Node.js uchun yengil framework.
-   Django – Python uchun kuchli framework.
-   Flask – Python uchun sodda va ixcham framework.
-   Laravel – PHP uchun juda mashhur framework.
-   Spring Boot – Java uchun keng tarqalgan framework.
-   ASP.NET Core – Microsoft C# uchun kuchli framework.

------------------------------------------------------------------------

Backend Dasturchi Vazifalari:

-   Ma’lumotlar bazasini loyihalash va boshqarish.
-   API yaratish (REST API, GraphQL).
-   Foydalanuvchi autentifikatsiyasi va xavfsizlikni ta’minlash.
-   Frontend bilan bog‘lanish uchun server logikasini yozish.
-   Loyihaning samaradorligi va tezkorligini ta’minlash.

------------------------------------------------------------------------

Backend Dasturchi Bo‘lish Uchun Bilish Kerak Bo‘lganlari:

1.  Bir yoki bir nechta backend dasturlash tillari (Node.js, Python,
    PHP, Java, C#).
2.  SQL va NoSQL ma’lumotlar bazalari.
3.  REST API va GraphQL.
4.  Git va GitHub bilan ishlash.
5.  Server va cloud xizmatlarini tushunish.
6.  Xavfsizlik (JWT, OAuth, HTTPS, shifrlash).

------------------------------------------------------------------------

Xulosa:

Backend dasturchi — foydalanuvchi ko‘ra olmaydigan, lekin barcha
ma’lumotlarni boshqaradigan va tizimni ishlashini ta’minlaydigan
mutaxassis.
Uning vazifasi ma’lumotlar oqimini to‘g‘ri boshqarish, xavfsizlikni
ta’minlash va frontend bilan uzviy ishlashdir.
<b>Pastdagi videoda dasturlash xaqqida to'liq tushuntirilgan 👇</b>
    """
    )
    await message.answer_video("BAACAgIAAxkBAAIFT2i1JEm1_TsDSDRsK5Qla6k-9VqxAAL6cgAC_KCpSTbwWgABmAji4DYE")
