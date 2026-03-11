from sqlalchemy.orm import Session
from sqlalchemy import select, delete

from app.models.tasks import Tasks
from app.models.user import Users
from app.schemas.task import GetTasksOfUser
from app.exceptions.exceptions import NoTaskForUser

class TaskRepository:
    def __init__(self, db : Session):
        self.db = db

    def create_task_repo(self, user_id : int, task) -> Tasks:
        '''  
            This method Create new Task and inserts into databse
        '''
        try : 

            task = Tasks(title=task.title, description=task.description, status=task.status, user_id= user_id)
            self.db.add(task)
            self.db.flush()
            self.db.refresh(task)

            return task
        
        except Exception as e:
            return e

    def get_task_by_user(self, user_id : int) -> GetTasksOfUser:
        '''   
            This methods gets all tasks from Database
        '''
        try : 
            is_admin = self.db.query(Users.is_admin).filter(Users.user_id == user_id).scalar()
            
            if is_admin :
                tasks = self.db.query(Tasks).all()
            else : 
                tasks = self.db.query(Tasks).filter(Tasks.user_id == user_id).all()
    
            task_dict = [
                {
                    "Task_id": t.task_id, 
                    "Title": t.title, 
                    "Description": t.description, 
                    "created_at": t.created_at, 
                    "user_id" : t.user_id
                } 
                for t in tasks
            ]
            
            return {"Tasks": task_dict}
        except Exception as e:
            return e

    def update_task_repo(self, user_id: int, task_id : int, task):
        '''  
            This method updates task details
        '''
        try : 

            db_task = self.db.execute(
                select(Tasks).filter(Tasks.task_id == task_id, Tasks.user_id == user_id)
            ).scalars().first()

            if not db_task:
                raise NoTaskForUser("Task does not exist", user_id=user_id, task_id=task_id)

            update_data = task.model_dump(exclude_unset=True)

            for key, value in update_data.items():
                setattr(db_task, key, value)

            self.db.flush()
            return db_task

        except Exception as e : 
            print(e)
            raise e

    def get_task_by_id_repo(self, task_id, user_id):
        '''   
            This method returns task by task id
        '''
        try :
            result = self.db.query(Tasks).filter(Tasks.task_id == task_id, Tasks.user_id == user_id).first()
            if not result :
                raise NoTaskForUser("Given Task does not exist for current user", user_id=user_id, task_id=task_id)
            
            return result

        except Exception as e:
            print(e)
            raise e
        
    def detete_task_by_id_repo(self, task_id, user_id):
        '''   
            This method verifies user and deletes task by task_id
        '''
        try : 
            result = self.db.query(Tasks).filter(Tasks.task_id == task_id, Tasks.user_id == user_id).first()
            print(result)

            if not result :
                raise NoTaskForUser("Given Task does not exist for current user so can not be deleted", user_id=user_id, task_id=task_id)
            
            self.db.execute(delete(Tasks).where(Tasks.task_id == task_id, Tasks.user_id == user_id))

            return {"message" : f"Task with id {task_id} is deleted"}

        except Exception as e :
            print(e)
            raise e