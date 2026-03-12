from pydantic import BaseModel, ConfigDict, Field
from datetime import datetime
from typing import List, Literal


class CreateTaskRequest(BaseModel):
    title : str 
    description : str 
    status: Literal["completed", "pending", "failed"] = "completed" 

class CreateTaskResponse(BaseModel):
    task_id : int
    title : str 
    description : str 
    status : str 
    created_at : datetime
    user_id : int

    model_config = ConfigDict(from_attributes=True)


class TaskResponse(BaseModel):
    Task_id : int
    Title : str
    Description : str
    created_at : datetime
    user_id : int


class GetTasksOfUser(BaseModel):
    Tasks : List[TaskResponse]


class UpdateTasksResponse(BaseModel):
    task_id : int
    title : str
    description :str
    status : str
    created_at: datetime
    user_id : int

    model_config = ConfigDict(from_attributes=True)


class GetasksResponse(BaseModel):
    task_id : int
    title : str
    description :str
    status : str
    created_at: datetime
    user_id : int

    model_config = ConfigDict(from_attributes=True)


class DeleteTaskResponse(BaseModel):
    message : str