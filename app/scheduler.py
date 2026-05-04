from apscheduler.schedulers.asyncio import AsyncIOScheduler
from datetime import datetime

scheduler = AsyncIOScheduler()


def start_scheduler():
    scheduler.start()


def schedule_task(bot, chat_id: int, text: str, run_date: datetime):
    scheduler.add_job(
        send_reminder,
        "date",
        run_date=run_date,
        args=(bot, chat_id, text)
    )


async def send_reminder(bot, chat_id: int, text: str):
    await bot.send_message(chat_id, f"🔔 Напоминание!\n\n{text}")