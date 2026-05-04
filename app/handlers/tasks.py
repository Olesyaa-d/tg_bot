from aiogram import Router, Bot
from aiogram.types import Message
from aiogram.filters import Command
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext

from datetime import datetime

from app.database.requests import (
    add_task,
    get_tasks,
    delete_task,
    mark_task_done
)
from app.scheduler import schedule_task

router = Router()



class AddTask(StatesGroup):
    waiting_for_title = State()
    waiting_for_datetime = State()


class DeleteTask(StatesGroup):
    waiting_for_number = State()


class DoneTask(StatesGroup):
    waiting_for_number = State()



@router.message(Command("add"))
async def add_task_start(message: Message, state: FSMContext):
    await message.answer("Введите текст задачи:")
    await state.set_state(AddTask.waiting_for_title)


@router.message(AddTask.waiting_for_title)
async def add_task_title(message: Message, state: FSMContext):
    await state.update_data(title=message.text)

    await message.answer("Введите дату и время (ДД.ММ.ГГГГ ЧЧ:ММ):")
    await state.set_state(AddTask.waiting_for_datetime)


@router.message(AddTask.waiting_for_datetime)
async def add_task_datetime(message: Message, state: FSMContext, bot: Bot):
    try:
        deadline = datetime.strptime(message.text, "%d.%m.%Y %H:%M")
    except ValueError:
        await message.answer("Неверный формат. Пример: 05.05.2026 18:00")
        return

    data = await state.get_data()
    title = data["title"]

    add_task(
        telegram_id=message.from_user.id,
        title=title,
        deadline=deadline
    )

    schedule_task(
        bot=bot,
        chat_id=message.chat.id,
        text=title,
        run_date=deadline
    )

    await message.answer("Задача добавлена с напоминанием 🔔")
    await state.clear()



@router.message(Command("tasks"))
async def show_tasks(message: Message):
    tasks = get_tasks(message.from_user.id)

    if not tasks:
        await message.answer("У тебя пока нет задач 🤷‍♀️")
        return

    text = "📋 Твои задачи:\n\n"

    for i, task in enumerate(tasks, start=1):
        status = "✅" if task.is_done else "❌"

        deadline_text = ""
        if task.deadline:
            deadline_text = f" (до {task.deadline.strftime('%d.%m %H:%M')})"

        text += f"{i}. {task.title}{deadline_text} {status}\n"

    await message.answer(text)



@router.message(Command("delete"))
async def delete_task_start(message: Message, state: FSMContext):
    tasks = get_tasks(message.from_user.id)

    if not tasks:
        await message.answer("У тебя нет задач для удаления 🤷‍♀️")
        return

    text = "Введите номер задачи для удаления:\n\n"

    for i, task in enumerate(tasks, start=1):
        text += f"{i}. {task.title}\n"

    await message.answer(text)
    await state.set_state(DeleteTask.waiting_for_number)


@router.message(DeleteTask.waiting_for_number)
async def delete_task_confirm(message: Message, state: FSMContext):
    if not message.text.isdigit():
        await message.answer("Пожалуйста, введи число ❗")
        return

    task_number = int(message.text)

    success = delete_task(
        telegram_id=message.from_user.id,
        task_index=task_number - 1
    )

    if success:
        await message.answer("Задача удалена ✅")
    else:
        await message.answer("Неверный номер задачи ❌")

    await state.clear()



@router.message(Command("done"))
async def done_task_start(message: Message, state: FSMContext):
    tasks = get_tasks(message.from_user.id)

    if not tasks:
        await message.answer("У тебя нет задач 🤷‍♀️")
        return

    text = "Введите номер задачи:\n\n"

    for i, task in enumerate(tasks, start=1):
        status = "✅" if task.is_done else "❌"
        text += f"{i}. {task.title} {status}\n"

    await message.answer(text)
    await state.set_state(DoneTask.waiting_for_number)


@router.message(DoneTask.waiting_for_number)
async def done_task_confirm(message: Message, state: FSMContext):
    if not message.text.isdigit():
        await message.answer("Пожалуйста, введи число ❗")
        return

    task_number = int(message.text)

    success = mark_task_done(
        telegram_id=message.from_user.id,
        task_index=task_number - 1
    )

    if success:
        await message.answer("Задача отмечена как выполненная ✅")
    else:
        await message.answer("Неверный номер задачи ❌")

    await state.clear()


     

