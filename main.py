import asyncio
import logging
import sys
from os import getenv

from aiogram import Bot, Dispatcher, html
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.filters import CommandStart
from aiogram.types import Message
from weather import citys, weath 

TOKEN = getenv("BOT_TOKEN")  # Heroku Config Vars'dan oladi

dp = Dispatcher()

@dp.message(CommandStart())
async def command_start_handler(message: Message) -> None:
    await message.answer(f"Salom <b>{message.from_user.full_name}</b>🤚\n12 ta viloyatdan birini tanlang:")
    for i in range(1,14):
        await message.answer(f"<code>{i}</code>: <b>{citys[i]}</b>")

@dp.message()
async def echo_handler(message: Message) -> None:
    if (message.text).isdigit():
        await message.answer(weath(int(message.text)))

async def main() -> None:
    bot = Bot(token=TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
    await dp.start_polling(bot)

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, stream=sys.stdout)
    asyncio.run(main())
