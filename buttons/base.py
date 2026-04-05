from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton, ReplyKeyboardMarkup, KeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder

from database.models import LearningCenterModel
from loader import _


async def phone_number_kb(language_code):
    kb = ReplyKeyboardMarkup(keyboard=[
        [
            KeyboardButton(
                text=_("Send phone number", locale=language_code),
                request_contact=True,
                icon_custom_emoji_id="5222404546575219535",
            )
        ],
    ], resize_keyboard=True, input_message_content=_("Send phone number", locale=language_code))
    return kb


async def location_kb(language_code):
    kb = ReplyKeyboardMarkup(keyboard=[
        [
            KeyboardButton(
                text=_("Send location", locale=language_code),
                request_location=True,
                icon_custom_emoji_id="5222404546575219535",
            )
        ],
    ], resize_keyboard=True, input_message_content=_("Send location", locale=language_code))
    return kb


async def choose_language_bt():
    kb = InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(
                text="O'zbek",
                callback_data='uz',
                icon_custom_emoji_id="5222404546575219535",
            )
        ],
        [
            InlineKeyboardButton(
                text="Русский",
                callback_data='ru',
                icon_custom_emoji_id="5228853994020941586",
            )
        ],
        [
            InlineKeyboardButton(
                text="English",
                callback_data='en',
                icon_custom_emoji_id="5224321781321442532",
            )
        ],
    ])
    return kb


async def choose_gender_bt(language_code):
    kb = InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(
                text=_("Male", locale=language_code),
                callback_data='male',
                icon_custom_emoji_id="5314678809373450691",
            )
        ],
        [
            InlineKeyboardButton(
                text=_("Female", locale=language_code),
                callback_data='female',
                icon_custom_emoji_id="5316790060677341262",
            )
        ],
    ])
    return kb


async def choose_lc_bt(language_code, location, region):
    kb = InlineKeyboardBuilder()

    datas = await LearningCenterModel.get_all()

    for data in datas:
        kb.add(
            InlineKeyboardButton(
                text=data.name,
                callback_data=f"{data.idn}",
                icon_custom_emoji_id=None,
            )
        )
    # Add paginators and search panel and multiple choosing
    # kb.add(
    #     InlineKeyboardButton(
    #
    #     )
    # )
    return kb


async def main_menu_kb(u, st_r: int=0):
    kb = InlineKeyboardBuilder()
    return kb.as_markup()
