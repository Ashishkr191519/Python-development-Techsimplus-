from fastapi import APIRouter, Depends
from src.task import controllers
from src.task.dtos import TaskSchema
from src.utils.db import get_db
from src.utils.helper import is_authenticated
from src.user.models import UserModel

task_route = APIRouter(prefix="/tasks")


@task_route.post("/create")
def create_task(body: TaskSchema, db=Depends(get_db),user:UserModel=Depends(is_authenticated)):

    return controllers.create_task(body, db,user)


@task_route.get("/all_task")
def get_all_task(db=Depends(get_db),user:UserModel=Depends(is_authenticated)):
    return controllers.get_task(db)



@task_route.get("/{task_id}")
def get_specific_task(task_id: int, db=Depends(get_db),user:UserModel=Depends(is_authenticated)):
    return controllers.get_specific_task(db, task_id)



@task_route.patch("/{task_id}")
def update_task(body: TaskSchema, task_id: int, db=Depends(get_db),user:UserModel=Depends(is_authenticated)):
    return controllers.update_task(db=db, task_id=task_id, body=body)

