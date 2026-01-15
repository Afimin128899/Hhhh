from aiogram import BaseMiddleware
from aiogram.types import TelegramObject
from services.users import is_banned

class BanMiddleware(BaseMiddleware):
    async def __call__(self, handler, event: TelegramObject, data: dict):
        user = data.get("event_from_user")
        if user and await is_banned(user.id):
            # silently ignore banned users
            return
        return await handler(event, data)
