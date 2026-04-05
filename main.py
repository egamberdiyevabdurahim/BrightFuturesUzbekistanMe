from aiogram import types, Router
from aiogram.filters import CommandStart
from aiogram.fsm.context import FSMContext

from buttons.base import main_menu_kb, choose_language_bt
from database.models import UserModel
from loader import _
from states.base import RegisterSt
from utils.emoji import emoji

router = Router()


@router.message(CommandStart())
async def start_command(
        message: types.Message,
        state: FSMContext=FSMContext,
        user: types.User=None
):
    if not user:
        user = message.from_user

    try:
        await state.clear()

    except Exception:
        pass

    u = await UserModel.get(chat_id=user.id)
    if u:
        try:
            await message.edit_text(
                text=f"{u.first_name}\n"+_("Hello, choose") + "👇",
                reply_markup=await main_menu_kb(u=u)
            )
        except Exception:
            await message.answer(
                text=f"{u.first_name}\n"+_("Hello, choose") + "👇",
                reply_markup=await main_menu_kb(u=u)
            )

    else:
        await message.answer(
            text=_("Choose your preferred language")+f"{emoji(5228760535532582734, '🇺🇳')}",
            reply_markup=await choose_language_bt()
        )
        await state.set_state(RegisterSt.language_code)
