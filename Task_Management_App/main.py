from fastapi import FastAPI
from src.utils.db import Base,engine
from src.task.models import Task_model
from src.task.routes import task_route
from src.user.routes import user_routes

Base.metadata.create_all(engine)

app = FastAPI(title="This is Task Managrment Application")
app.include_router(task_route)
app.include_router(user_routes)
