from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.utils.i18n import I18n
from aiogram import Dispatcher, Bot
from aiogram.fsm.storage.memory import MemoryStorage

from database.config import BOT_TOKEN


bot = Bot(token=BOT_TOKEN)
dp = Dispatcher(storage=MemoryStorage(), default=DefaultBotProperties(parse_mode=ParseMode.HTML))

i18n = I18n(path="locales", default_locale="en", domain="lang")
_ = i18n.gettext
