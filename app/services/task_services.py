from sqlalchemy.orm import Session

from app.repositories.task_repository import TaskRepository
from app.core.dependencies import get_current_user
from app.schemas.task import CreateTaskRequest
from app.exceptions.exceptions import TokenExpired
from app.core.security import is_expired
from app.schemas.token import Token


class TaskServices:
    def __init__(self, db : Session):
        self.db = db
        self.repo = TaskRepository(db)

    def create_task_service(self, token : Token, task : CreateTaskRequest):
        '''  
            This method get user_id from token and creates new task for that use_id
        '''

        user_data = get_current_user(token)

        if is_expired(user_data.get("exp")): 
            raise TokenExpired("Token is expired")

        with self.db.begin() :
            task = self.repo.create_task_repo(user_data.get("user_id"), task)
            print(task)
            self.db.commit()
            return task
        
    def get_tasks_user(self, token : Token):
        '''   
            This methods verifies user id and gets all tasks for that user
        '''
        user_data = get_current_user(token)

        if is_expired(user_data.get("exp")): 
            raise TokenExpired("Token is expired")

        with self.db.begin():
            return self.repo.get_task_by_user(user_data.get("user_id"))
        
    def update_user_task(self, token : Token, task_id, task):
        '''   
            This method updates tasks based on user_id and Task_id
        '''
        user_data = get_current_user(token)

        if is_expired(user_data.get("exp")): 
            raise TokenExpired("Token is expired")

        with self.db.begin():
            return self.repo.update_task_repo(user_data.get("user_id"), task_id, task)
            
    def get_task_by_id_service(self, token : Token, task_id : int):
        '''   
            This method returns task of given task_id
        '''
        user_data = get_current_user(token)

        if is_expired(user_data.get("exp")): 
            raise TokenExpired("Token is expired")

        with self.db.begin():
            return self.repo.get_task_by_id_repo(task_id, user_data.get("user_id"))
        
    def delete_task_service(self, token : Token, task_id : int):
        '''  
            This method detetes tasks based pn task_id
        '''
        user_data = get_current_user(token)

        if is_expired(user_data.get("exp")): 
            raise TokenExpired("Token is expired")

        with self.db.begin():
            return self.repo.detete_task_by_id_repo(task_id, user_data.get("user_id"))