from aiogram.fsm.state import State, StatesGroup

class Form(StatesGroup):
    first_name = State()
    last_name = State()
    telefon = State()
    telefon2 = State()
    manzil = State()
    kurs = State()
    tasdiqlash = State()