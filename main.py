import asyncio
import logging
import os
import sys

from aiogram import Bot, Dispatcher
from aiogram.filters import Command
from aiogram.types import Message
from dotenv import load_dotenv

# Working directory va sys.path sozlash
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
os.chdir(BASE_DIR)
sys.path.insert(0, BASE_DIR)

load_dotenv()

from handlers.shop_handler import router as shop_router
from keyboards.default_kb import main_menu

TOKEN = os.getenv("BOT_TOKEN")
bot = Bot(token=TOKEN)
dp = Dispatcher()

logging.basicConfig(level=logging.INFO)

dp.include_router(shop_router)


@dp.message(Command("start"))
async def cmd_start(message: Message):
    await message.answer(
        f"👋 Salom, <b>{message.from_user.first_name}</b>!\n\n"
        "🪑 <b>Mebel Do'koni Bot</b>ga xush kelibsiz!\n\n"
        "Bu yerda siz:\n"
        "• 🛋 Sifatli mebellarni ko'rishingiz\n"
        "• 💰 Narxlar bilan tanishishingiz\n"
        "• 🚛 Yetkazib berish haqida bilishingiz\n"
        "• 📍 Filiallarimizga tashrif buyurishingiz mumkin\n\n"
        "Menyudan foydalaning 👇",
        reply_markup=main_menu(),
        parse_mode="HTML"
    )


@dp.message(Command("help"))
async def cmd_help(message: Message):
    await message.answer(
        "<b>📌 Bot buyruqlari:</b>\n\n"
        "/start — Qayta boshlash\n"
        "/help — Yordam\n\n"
        "Menyudan foydalaning 👇",
        reply_markup=main_menu(),
        parse_mode="HTML"
    )


async def main():
    logging.info("🪑 Mebel Bot ishga tushdi!")
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
