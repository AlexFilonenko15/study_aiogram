import os
import asyncio
from aiogram import Bot, Dispatcher, types


from dotenv import load_dotenv, find_dotenv
load_dotenv(find_dotenv())

from handlers.user_private import user_private_router
from common.bot_cmds_list import private
from handlers.user_group import user_group_router
from handlers.admin_private import admin_router



ALOWED_UPDATES = ['message', 'edited_message']

bot = Bot(token=os.getenv('BOT_TOKEN'))
db = Dispatcher()
bot.my_admins_list = []

db.include_routers(user_private_router, user_group_router, admin_router)



async def main():
    await bot.delete_webhook(drop_pending_updates=True)
    await bot.set_my_commands(commands=private, scope=types.BotCommandScopeAllPrivateChats())
    await db.start_polling(bot, allowed_updates=ALOWED_UPDATES)

asyncio.run(main())