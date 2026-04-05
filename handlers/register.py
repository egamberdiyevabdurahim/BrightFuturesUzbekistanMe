from datetime import datetime

from aiogram import types, Router, F
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext

from buttons.base import choose_gender_bt, phone_number_kb, location_kb, choose_lc_bt
from filters.role import RoleFilter
from loader import _
from states.base import RegisterSt
from utils.emoji import emoji

router = Router()


@router.callback_query(RoleFilter([99]))
async def register_language_code_hl(call: types.CallbackQuery, state: FSMContext):
    language_code = call.data
    await state.update_data(language_code=language_code)

    await call.message.answer(text=_("Enter you name", locale=language_code)+"(Ex: Abdurahim)" + emoji(5282744529231815779, '🪶'))
    await state.set_state(RegisterSt.first_name)


@router.message(RegisterSt.first_name)
async def register_first_name_hl(mess: types.Message, state: FSMContext):
    first_name = mess.text.strip()
    await state.update_data(first_name=first_name)
    st_data = await state.get_data()
    language_code = st_data.get('language_code')

    await mess.answer(text=_("Enter you surname", locale=language_code) + "(Ex: Egamberdiyev)" + emoji(5348060643817715492, '🪶'))
    await state.set_state(RegisterSt.last_name)


@router.message(RegisterSt.last_name)
async def register_last_name_hl(mess: types.Message, state: FSMContext):
    last_name = mess.text.strip()
    await state.update_data(last_name=last_name)
    st_data = await state.get_data()
    language_code = st_data.get('language_code')

    await mess.answer(
        text=_("Choose your gender", locale=language_code) + emoji(5213414754822925735, '🖱'),
        reply_markup=await choose_gender_bt(language_code=language_code)
    )
    await state.set_state(RegisterSt.gender)


@router.callback_query(RegisterSt.gender)
async def register_gender_hl(call: types.CallbackQuery, state: FSMContext):
    await state.update_data(gender=call.data)
    st_data = await state.get_data()
    language_code = st_data.get('language_code')

    await call.message.answer(
        text=_("Enter your birth year", locale=language_code)+"(Ex: 2000)" + emoji(5370999492914976897, '🎂')
    )
    await state.set_state(RegisterSt.birth_year)


@router.message(RegisterSt.birth_year)
async def register_birth_year_hl(mess: types.Message, state: FSMContext):
    st_data = await state.get_data()
    language_code = st_data.get('language_code')
    birth_year = mess.text
    if 1940 > int(birth_year) or int(birth_year) > int(datetime.now().year)-3:
        await mess.answer(
            text=_(f"Come-on, you cannot be {birth_year}. Please enter exact year", locale=language_code),
        )
    await state.update_data(birth_year=mess.text)

    await mess.answer(
        text=_("Send your phone number", locale=language_code) + emoji(5350645114618265959, '📞'),
        reply_markup=await phone_number_kb(language_code=language_code)
    )
    await state.set_state(RegisterSt.phone_number)


@router.message(RegisterSt.phone_number)
async def register_phone_number_hl(mess: types.Message, state: FSMContext):
    st_data = await state.get_data()
    language_code = st_data.get('language_code')
    phone_number = mess.contact.phone_number if mess.contact.phone_number else mess.text
    await state.update_data(phone_number=phone_number)

    await mess.answer(
        text=_("Send your location", locale=language_code) + emoji(5350645114618265959, '📞'),
        reply_markup=await location_kb(language_code=language_code)
    )
    await state.set_state(RegisterSt.longitude)


@router.message(RegisterSt.longitude, F.location)
async def register_location_hl(mess: types.Message, state: FSMContext):
    st_data = await state.get_data()
    language_code = st_data.get('language_code')
    location = mess.location
    await state.update_data(longitude=location.longitude, latitude=location.latitude)
    # region = await region_detector(longitude=location.longitude, latitude=location.latitude)

    await mess.answer(
        text=_("Choose your school/learning centers", locale=language_code) + emoji(5350645114618265959, '📞'),
        reply_markup=await choose_lc_bt(language_code=language_code, location=location, region=...)
    )
    await state.set_state(RegisterSt.longitude)
