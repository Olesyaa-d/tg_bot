from app.database.db import SessionLocal
from app.database.models import User, Task
from datetime import datetime

def get_or_create_user(telegram_id: int, name: str):
    session = SessionLocal()

    user = session.query(User).filter_by(telegram_id=telegram_id).first()

    if not user:
        user = User(telegram_id=telegram_id, name=name)
        session.add(user)
        session.commit()

    session.close()
    return user


def add_task(telegram_id: int, title: str, deadline: datetime = None):
    session = SessionLocal()

    user = session.query(User).filter_by(telegram_id=telegram_id).first()

    if not user:
        session.close()
        return

    task = Task(user_id=user.id, title=title, deadline=deadline)
    session.add(task)
    session.commit()

    session.close()


def get_tasks(telegram_id: int):
    session = SessionLocal()

    user = session.query(User).filter_by(telegram_id=telegram_id).first()

    tasks = session.query(Task).filter_by(user_id=user.id).all()

    session.close()
    return tasks
def delete_task(telegram_id: int, task_index: int):
    session = SessionLocal()

    user = session.query(User).filter_by(telegram_id=telegram_id).first()

    if not user:
        session.close()
        return False

    tasks = session.query(Task).filter_by(user_id=user.id).all()

    if task_index < 0 or task_index >= len(tasks):
        session.close()
        return False

    task_to_delete = tasks[task_index]
    session.delete(task_to_delete)
    session.commit()

    session.close()
    return True
def mark_task_done(telegram_id: int, task_index: int):
    session = SessionLocal()

    user = session.query(User).filter_by(telegram_id=telegram_id).first()

    if not user:
        session.close()
        return False

    tasks = session.query(Task).filter_by(user_id=user.id).all()

    if task_index < 0 or task_index >= len(tasks):
        session.close()
        return False

    task = tasks[task_index]
    task.is_done = True

    session.commit()
    session.close()

    return True