from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

main_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="/add"), KeyboardButton(text="/tasks")],
        [KeyboardButton(text="/done"), KeyboardButton(text="/delete")]
    ],
    resize_keyboard=True
)