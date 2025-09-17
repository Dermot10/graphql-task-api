from typing import List, Optional
from datetime import datetime
from sqlalchemy.orm import Session
from sqlalchemy import select
from . import models


def get_task(db: Session, task_id: str) -> Optional[models.Task]:
    return db.get(models.Task, task_id)


def list_tasks(db: Session, search: Optional[str] = None) -> List[models.Task]:
    stmt = select(models.Task)
    if search:
        stmt = stmt.where(models.Task.title.ilike(f"%{search}%"))
    results = db.scalars(stmt).all()
    return results


def list_tasks_by_status(db: Session, completed: bool) -> List[models.Task]:
    stmt = select(models.Task).where(models.Task.completed == completed)
    return db.scalars(stmt).all()


def create_task(db: Session, title: str) -> models.Task:
    now = datetime.utcnow()
    task = models.Task(title=title, completed=False,
                       created_at=now, updated_at=now)
    db.add(task)
    db.commit()
    db.refresh(task)
    return task


def toggle_task(db: Session, task_id: str) -> models.Task:
    task = get_task(db, task_id)
    if not task:
        return None
    task.completed = True if not task.completed else False
    task.updated_at = datetime.utcnow()
    db.add(task)
    db.commit()
    db.refresh(task)
    return task


def mark_all_completed(db: Session) -> List[models.Task]:
    stmt = select(models.Task)
    tasks = db.scalars(stmt).all()
    for task in tasks:
        task.completed = True
        task.updated_at = datetime.utcnow()
    db.commit()
    return tasks


def delete_task(db: Session, task_id: str) -> models.Task:
    task = get_task(db, task_id)
    if not task:
        return None
    deleted = models.Task(
        id=task.id,
        title=task.title,
        completed=task.completed,
        created_at=task.created_at,
        updated_at=task.updated_at,
    )
    db.delete(task)
    db.commit()
    return deleted
