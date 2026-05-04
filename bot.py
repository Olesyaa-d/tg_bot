import asyncio
from aiogram import Bot, Dispatcher
from aiogram.types import BotCommand

from app.config import BOT_TOKEN
from app.handlers import start, tasks
from app.database.db import init_db
from app.scheduler import start_scheduler


async def set_commands(bot: Bot):
    commands = [
        BotCommand(command="start", description="Запустить бота"),
        BotCommand(command="add", description="Добавить задачу"),
        BotCommand(command="tasks", description="Список задач"),
        BotCommand(command="delete", description="Удалить задачу"),
        BotCommand(command="done", description="Отметить выполненной"),
    ]
    await bot.set_my_commands(commands)


async def main():
    print("Инициализация БД...")
    init_db()

    bot = Bot(token=BOT_TOKEN)
    dp = Dispatcher()

    # подключаем handlers
    dp.include_router(start.router)
    dp.include_router(tasks.router)

    # устанавливаем меню команд
    await set_commands(bot)

    # запускаем планировщик
    print("Запуск планировщика...")
    start_scheduler()

    print("Бот запущен...")

    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())