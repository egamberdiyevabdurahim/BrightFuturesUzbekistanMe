from aiogram.filters import BaseFilter
from aiogram.types import Message, CallbackQuery

from database.models import UserModel
from utils.logger import error_logger


class RoleFilter(BaseFilter):
    def __init__(self, roles: list[int]):
        self.roles = roles

    async def __call__(self, obj: Message | CallbackQuery) -> bool:
        user = None

        try:
            chat_id = obj.from_user.id
            user = await UserModel.get(chat_id=chat_id)
            # Since role is nullable=False, we can directly check user.role
            if user and user.role in self.roles:
                return True

            return False

        except Exception as e:
            u_idn = user.idn if user else None
            await error_logger(u_idn=u_idn, description=str(e), error_pl='RoleFilter')
            return False