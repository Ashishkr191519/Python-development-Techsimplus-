from src.task.dtos import TaskSchema
from sqlalchemy.orm import Session
from src.task.models import Task_model
from fastapi import HTTPException


def create_task(body: TaskSchema, db: Session):
    data = body.model_dump()
    new_task = Task_model(
        title=data["title"],
        description=data["description"],
        is_completed=data["is_completed"],
    )
    db.add(new_task)
    db.commit()
    db.refresh(new_task)

    return {"status": "Task created successfully", "data": new_task}


def get_task(db: Session):
    task = db.query(Task_model).all()
    return {"All Data is ": task}


def get_specific_task(db: Session, task_id: int):
    specific_task = db.query(Task_model).get(task_id)
    if not specific_task:
        return HTTPException(status_code=404, detail="I Task id is not valid")
    return {"Status": "Task Fetched successfully", "data": specific_task}


def update_task(db: Session, task_id: int, body: TaskSchema):
    task = db.query(Task_model).get(task_id)
    if not task:
        return HTTPException(status_code=404, detail="Task id is not valid")

    body = body.model_dump()
    for feild, value in body.items():
        setattr(task, feild, value)

    db.commit()
    db.refresh(task)

    return {"status": "Task updated Successdully", "data": task}
