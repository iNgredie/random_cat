import asyncio
import logging
import aiohttp

from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import BufferedInputFile

from config import TELEGRAM_BOT_TOKEN, CAT_URL

logging.basicConfig(level=logging.INFO)


async def fetch_cat_image() -> bytes:
    async with aiohttp.ClientSession() as session:
        async with session.get(CAT_URL) as resp:
            return await resp.read()


async def start_handler(message: types.Message):
    await message.answer("Привет! Напиши /cat чтобы получить котика 🐱")


async def cat_handler(message: types.Message):
    await message.answer("Ищу котика...")

    img_bytes = await fetch_cat_image()
    file = BufferedInputFile(
        img_bytes,
        filename="cat.jpg"
    )

    await message.answer_photo(photo=file, caption="Вот твой кот 🐾")


async def main():
    bot = Bot(token=TELEGRAM_BOT_TOKEN)
    dp = Dispatcher()

    dp.message.register(start_handler, Command("start"))
    dp.message.register(cat_handler, Command("cat"))

    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
