import os
import asyncio
from aiogram import Bot, Dispatcher, types


from dotenv import load_dotenv, find_dotenv

load_dotenv(find_dotenv())

from handlers.user_private import user_private_router
from handlers.user_group import user_group_router
from handlers.admin_private import admin_router

from common.bot_cmds_list import private

from database.engine import create_db, drop_db, session_maker

from middlewares.db import DataBaseSession

ALOWED_UPDATES = ['message', 'edited_message']

bot = Bot(token=os.getenv('BOT_TOKEN'))
dp = Dispatcher()
bot.my_admins_list = []

dp.include_routers(user_private_router, user_group_router, admin_router)


async def on_startup(bot):
    run_param = False
    if run_param:
        await drop_db()

    await create_db()


async def on_shotdown(bot):
    print('Bot is sleeping')


async def main():
    dp.startup.register(on_startup)
    dp.shutdown.register(on_shotdown)

    dp.update.middleware(DataBaseSession(session_poll=session_maker))

    await bot.delete_webhook(drop_pending_updates=True)
    await bot.set_my_commands(commands=private, scope=types.BotCommandScopeAllPrivateChats())
    await dp.start_polling(bot, allowed_updates=dp.resolve_used_update_types())

asyncio.run(main())