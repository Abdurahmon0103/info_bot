from aiogram import Router, F
from aiogram.types import Message, chat_member_updated
from aiogram.types.chat_member import ChatMember
from aiogram.filters import Command
desktop_router: Router = Router()
@desktop_router.message(F.text == "🖥️ Desktop")
async def process_any_message(message: Message):
    await message.reply(
    """
    🖥️ Desktop dasturlash nima?

Desktop dasturlash — bu kompyuterlar (Windows, Linux, macOS) uchun ilovalar yaratish sohasi. Masalan:

Telegram Desktop

Microsoft Word / Excel

Photoshop

VS Code

O‘yinlar (Minecraft, Counter-Strike)

🔹 Desktop dasturlash turlari

Native dasturlar — faqat bitta operatsion tizim uchun yoziladi:

Windows → C#, C++, .NET

Linux → C, C++, Python, GTK, Qt

macOS → Swift, Objective-C

Cross-platform dasturlar — bitta kod bilan Windows, Linux va macOS’da ishlaydi:

Python → PyQt, Tkinter, Kivy

Java → Swing, JavaFX

Electron (JavaScript) → VS Code, Discord kabi dasturlar shu bilan yozilgan

C++ / Qt → professional darajadagi kuchli desktop dasturlar

🔹 Desktop dasturlar turlari

Ofis dasturlari (matn yozish, jadval, taqdimot)

Grafik dasturlar (Photoshop, Paint, CorelDraw)

Multimedia dasturlar (musiqa, video player)

O‘yinlar (2D va 3D)

Maxsus dasturlar (hisob-kitob, avtomatlashtirish, monitoring)

🔹 Qaysi tillar ko‘p ishlatiladi?

Python → tez boshlash uchun juda yaxshi (Tkinter, PyQt, Kivy).

C# (.NET, WPF, WinForms) → Windows uchun eng mashhuri.

Java → cross-platform, barqaror.

C++ / Qt → kuchli va professional.

Electron (JavaScript + HTML + CSS) → web texnologiyalardan foydalanib desktop dastur qilish.
<b>Pastdagi videoda dasturlash xaqqida to'liq tushuntirilgan 👇</b>
    """
    )
    await message.answer_video("BAACAgIAAxkBAAIFdmi1KAvdLlB7Sq9Q0CX0bzSYWmfxAAIvcwAC_KCpSf6RAfQBgcndNgQ")
