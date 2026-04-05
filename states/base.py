from aiogram.fsm.state import StatesGroup, State


class RegisterSt(StatesGroup):
    language_code = State()
    first_name = State()
    last_name = State()
    gender = State()
    birth_year = State()
    phone_number = State()
    longitude = State()
    latitude = State()
    about = State()
