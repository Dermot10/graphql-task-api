import strawberry
from strawberry.types import Info
from typing import List, Optional
from datetime import datetime
from . import crud, models
from sqlalchemy.orm import Session


@strawberry.type
class TaskType:
    id: strawberry.ID
    title: str
    completed: bool
    created_at: datetime
    updated_at: datetime


def _to_task_type(task_model) -> TaskType:
    return TaskType(
        id=strawberry.ID(task_model.id),
        title=task_model.title,
        completed=task_model.completed,
        created_at=task_model.created_at,
        updated_at=task_model.updated_at,
    )


@strawberry.type
class Query:
    @strawberry.field
    def tasks(self, info: Info, search: Optional[str] = None) -> List[TaskType]:
        """Return all tasks. Optional `search` filters by title (case-insensitive)"""
        db: Session = info.context["db"]
        task_models = crud.list_tasks(db, search=search)
        return [_to_task_type(task)for task in task_models]

    @strawberry.field
    def task(self, info: Info, id: strawberry.ID) -> Optional[TaskType]:
        """Returns single task. Search by task id"""
        db: Session = info.context["db"]
        task = crud.get_task(db, str(id))
        return _to_task_type(task) if task else None

    @strawberry.field
    def tasks_by_status(self, info: Info, completed: bool) -> List[TaskType]:
        db: Session = info.context["db"]
        task_models = crud.list_tasks_by_status(db, completed)
        return [_to_task_type(task) for task in task_models]


@strawberry.type
class Mutation:

    @strawberry.mutation
    def add_task(self, info: Info, title: str) -> TaskType:
        """Creates a single task"""
        db: Session = info.context["db"]
        task = crud.create_task(db, title=title)
        return _to_task_type(task)

    @strawberry.mutation
    def toggle_task(self, info: Info, id: strawberry.ID) -> Optional[TaskType]:
        """Toggles completion flag boolean status"""
        db: Session = info.context["db"]
        task = crud.toggle_task(db, str(id))
        return _to_task_type(task) if task else None

    @strawberry.mutation
    def complete_all_tasks(self, info: Info) -> List[TaskType]:
        db: Session = info.context["db"]
        updated_tasks = crud.mark_all_completed(db)
        return [_to_task_type(task) for task in updated_tasks]

    @strawberry.mutation
    def delete_task(self, info: Info, id: strawberry.ID) -> Optional[TaskType]:
        """Deletes a single task. ID used to identify task"""
        db: Session = info.context["db"]
        deleted = crud.delete_task(db, str(id))
        return _to_task_type(deleted) if deleted else None


schema = strawberry.Schema(query=Query, mutation=Mutation)
