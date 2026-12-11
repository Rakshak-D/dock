from dock.database import engine
from sqlalchemy import text
from dock.schemas.tasks import TaskCreate

def get_all_tasks():
    
    with engine.connect() as connection:
        
        result=connection.execute(text("SELECT * FROM tasks"))
        
        return [dict(row) 
                for row in result.mappings().all()]

def get_pending_tasks():
    
    with engine.connect() as connection:
        result=connection.execute(text("""SELECT * FROM tasks 
                                       WHERE completed IS False"""))        
        return [dict(row)
                for row in result.mappings().all()]
        
def get_task(task_id:int):
    with engine.connect() as connection:
        
        result=connection.execute(text("""
                                       SELECT * FROM tasks 
                                       WHERE id=:id"""),
                                  {"id":task_id})        
        
        return [dict(result.mappings().one_or_none())]

def create_task(task:TaskCreate):
    
    with engine.begin() as connection:
        result=connection.execute(text("""INSERT INTO tasks(title,project_id)
        values(:title,:project_id)
        returning *"""),
        task.model_dump()
        )
        
        new_task=dict(result.mappings().one())
        
        return new_task
    
print(create_task(task=TaskCreate(title="Learning ml")))    
    
  