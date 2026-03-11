from typing import Annotated
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.dependencies import get_db
from app.core.dependencies import oauth2_scheme, OAuth2PasswordRequestForm
from app.services.task_services import TaskServices
from app.schemas.task import (CreateTaskRequest, CreateTaskResponse, 
                              GetTasksOfUser, UpdateTasksResponse, 
                              GetasksResponse, DeleteTaskResponse
                              )

task_router = APIRouter()


@task_router.post("/task", response_model=CreateTaskResponse)
def create_task(task_details : CreateTaskRequest, token : str = Depends(oauth2_scheme), db : Session = Depends(get_db)):
    return TaskServices(db).create_task_service(token, task_details)


@task_router.get("/task", response_model=GetTasksOfUser)
def get_task_user(token : str = Depends(oauth2_scheme), db : Session = Depends(get_db)):
    return TaskServices(db).get_tasks_user(token)


@task_router.put("/task/{id}", response_model=UpdateTasksResponse)
def update_task(id: int, task : CreateTaskRequest, token : str = Depends(oauth2_scheme), db : Session = Depends(get_db)):
    return TaskServices(db).update_user_task(token, id, task)


@task_router.get("/task/{id}", response_model=GetasksResponse)
def get_task_by_id(id : int, token : str = Depends(oauth2_scheme), db : Session = Depends(get_db)):
    return TaskServices(db).get_task_by_id_service(token, id)


@task_router.delete("/tasks/{id}", response_model=DeleteTaskResponse)
def delete_task_by_id(id: int, token : str = Depends(oauth2_scheme), db : Session = Depends(get_db)):
    return TaskServices(db).delete_task_service(token, id)