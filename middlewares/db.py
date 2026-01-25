from typing import Callable, Dict, Any, Awaitable
from aiogram import BaseMiddleware 
from aiogram.types import TelegramObject
from sqlalchemy.ext.asyncio import async_sessionmaker


class DataBaseSession(BaseMiddleware):
    def __init__(self, session_poll: async_sessionmaker):
        self.sesion_poll = session_poll

    async def __call__(
            self,
            handler: Callable[[TelegramObject, Dict[str, Any]], Awaitable[Any]],
            event: TelegramObject,
            data: Dict[str, Any],
            ):
        async with self.sesion_poll() as session:
            data['session'] = session
            return await handler(event, data)





# class DebugMiddleware(BaseMiddleware):
#     async def __call__(self, handler, event, data):
#         print("1️⃣ middleware")

#         result = await handler(event, data)

#         print("3️⃣ middleware после")

#         return result