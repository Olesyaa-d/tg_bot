from aiogram import Router
from aiogram.types import Message
from aiogram.filters import CommandStart

from app.database.requests import get_or_create_user
from app.keyboards.main import main_keyboard

router = Router()


@router.message(CommandStart())
async def start_handler(message: Message):
    get_or_create_user(
        telegram_id=message.from_user.id,
        name=message.from_user.full_name
    )

    await message.answer(
        "Ты зарегистрирован ✅\n\nВыбери действие 👇",
        reply_markup=main_keyboard
    )