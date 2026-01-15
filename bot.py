import asyncio
import logging
from aiogram import Bot, Dispatcher
from config import BOT_TOKEN
from database import connect_db, init_db
from handlers import routers
from middlewares.ban import BanMiddleware

logging.basicConfig(level=logging.INFO)

async def main():
    bot = Bot(BOT_TOKEN, parse_mode="HTML")
    dp = Dispatcher()

    # middlewares
    dp.update.middleware(BanMiddleware())

    # db
    await connect_db()
    await init_db()

    # routers
    for r in routers:
        dp.include_router(r)

    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
