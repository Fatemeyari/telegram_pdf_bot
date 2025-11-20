import asyncio
from aiogram import Bot , Dispatcher
from dotenv import load_dotenv

import os

from bot import handlers

load_dotenv()
token=os.getenv("TOKEN_BOT")

bot=Bot(token)
dp = Dispatcher()
dp.include_router(handlers.router)


async def main():
    print("Bot is running...")
    await dp.start_polling(bot)


if __name__=="__main__":
    asyncio.run(main())

