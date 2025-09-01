from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from aiogram.fsm.context import FSMContext
from states.signup import Form
from keyboards.kurslar_keyboard import kurs
from loader import bot


signup_router: Router = Router()


@signup_router.callback_query(F.data == "signup")
async def first_state_func(message: Message, state: FSMContext):
    await state.set_state(Form.first_name)
    await bot.send_message(chat_id=message.from_user.id,text="Ismingizni kiriting: ")
    
    
@signup_router.message(Form.first_name)
async def last_func(message: Message, state: FSMContext):
    await state.update_data(first_name=message.text)
    await state.set_state(Form.last_name)
    await bot.send_message(chat_id=message.from_user.id,text="Familiyangizni kiriting: ")
    
    
@signup_router.message(Form.last_name)
async def phone_func(message: Message, state: FSMContext):
    await state.update_data(last_name=message.text)
    await state.set_state(Form.telefon)
    await bot.send_message(chat_id=message.from_user.id,text="Telefon raqam kiriting: ")
    
    
@signup_router.message(Form.telefon)
async def phone2_func(message: Message, state: FSMContext):
    await state.update_data(phone=message.text)
    
    await state.set_state(Form.telefon2)
    await bot.send_message(chat_id=message.from_user.id,text="Qo'shimcha telefon raqam kiriting: ")
    

@signup_router.message(Form.telefon2)
async def manzil_func(message: Message, state: FSMContext):
    await state.update_data(phone2=message.text)
    await state.set_state(Form.kurs)
    await bot.send_message(chat_id=message.from_user.id,text="Manzilingizni kiriting: ")
    
@signup_router.message(Form.kurs)
async def kurs_func(message: Message, state: FSMContext):
    await state.set_state(Form.tasdiqlash)
    await state.update_data(manzil=message.text)
    await bot.send_message(chat_id=message.from_user.id,text="Pastdagi menuda kursni tanlang: ", reply_markup=kurs)
    
    
@signup_router.message(Form.tasdiqlash)
async def end_func(message: Message, state: FSMContext):
    data = await state.update_data(kurs=message.text)
    
    matn = "Sizning ma'lumotlaringiz: \n\n"
    
    matn += f"Ism: {data["first_name"]}\n"
    matn += f"Familiya: {data["last_name"]}\n"
    matn += f"Telefon raqam: {data["phone"]}\n"
    matn += f"Qo'shimcha telefon raqam: {data["phone2"]}\n"
    matn += f"Manzil: {data["manzil"]}\n"
    matn += f"Tanlangan kurs: {data["kurs"]}"
    
    

    await bot.send_message(chat_id="-1003073215342",text=matn)
    