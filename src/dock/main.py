from fastapi import FastAPI,HTTPException
from pydantic import BaseModel,Field,ConfigDict
from dock.database import engine
from sqlalchemy import text
from sqlalchemy.exc import IntegrityError
from psycopg.errors import ForeignKeyViolation,UniqueViolation

app=FastAPI(title="dock")
class TaskStatusUpdate(BaseModel):
    completed:bool
    
class TaskCreate(BaseModel):
    model_config=ConfigDict(str_strip_whitespace=True)
    
    title:str=Field(min_length=1,max_length=200)
    project_id:int|None=Field(default=None,gt=0)

class ProjectCreate(BaseModel):
    model_config=ConfigDict(str_strip_whitespace=True)
    
    name:str=Field(min_length=1,max_length=200)
    description:str|None=Field(default=None,max_length=300)
    
@app.get("/")
def dock():
    return "dock"
@app.get("/tasks")
def get_tasks():
    with engine.connect() as connection:
        result=connection.execute(
            text("SELECT * FROM tasks")
        )
        
        return [dict(row) for row in result.mappings()]

@app.get("/tasks/pending")    
def get_pending_tasks():
    with engine.connect() as connection:
        result=connection.execute(
            text("SELECT * FROM tasks WHERE completed = false ")
        )    
        
        return [dict(row) for row in result.mappings()]

@app.get("/tasks/completed")
def get_completed_tasks():
    with engine.connect() as connection:
        result=connection.execute(
            text("SELECT * from tasks where completed=true ")
        )
        return [dict(row) for row in result.mappings()]
    
@app.get("/projects")
def get_projects():
    with engine.connect() as connection:
        result=connection.execute(
            text("SELECT * FROM projects")
        )    
        return [dict(row) for row in result.mappings()]
    
@app.get("/stats")
def get_task_stats():
    with engine.connect() as connecton:
        result=connecton.execute(
            text("""SELECT count(*) as total,
                 count(*) filter(where completed=true) as completed,
                 count(*) filter(where completed=false) as pending
                 from tasks""")
        )    
        return dict(result.mappings().one())
    
@app.get("/tasks/{task_id}") 
def get_task(task_id:int):
    
    with engine.connect() as connection:
        result=connection.execute(
            text("SELECT * from tasks where id = :id "),
            {"id":task_id}
        )   
        task=result.mappings().one_or_none()
        
        if task is None:
            raise HTTPException(
                status_code=404,
                detail="Task not found"
            )
        return dict(task)    

@app.get("/projects/{project_id}") 
def get_project(project_id:int):
    with engine.connect() as connection:
        result=connection.execute(
            text("SELECT * from projects where id=:id"),
            {"id":project_id}
        )   
        project=result.mappings().one_or_none()
        
        if project is None:
            raise HTTPException(
                status_code=404,
                detail="Project not found"
            )
            
        return dict(project)    
    
@app.post("/tasks",status_code=201)
def create_task(task:TaskCreate):
    try:
        with engine.begin() as connection:
            result=connection.execute(
                text("""INSERT into tasks(title,project_id)
                values(:title,:project_id)
                returning *
                """),
                task.model_dump()
            )
            
            new_task=dict(result.mappings().one())
            
            return new_task
    except IntegrityError as e:
        if isinstance(e.orig,ForeignKeyViolation):
            raise HTTPException(status_code=422,detail="Referenced project does not exist.")
        
        raise
    
@app.post("/projects",status_code=201)
def create_project(project:ProjectCreate):
    try:
        with engine.begin() as connection:
            result=connection.execute(
                text("""Insert into projects(name,description)
                    values(:name,:description)
                    returning *
                    """),
                project.model_dump()
            )
            new_project=dict(result.mappings().one())
            
            return new_project
    except IntegrityError as e:
        if isinstance(e.orig,UniqueViolation):
            raise HTTPException(status_code=409,detail="Project already exists.")

        raise
    
@app.patch("/tasks/{task_id}")
def update_task(task_id:int,task:TaskStatusUpdate):
    with engine.begin() as connection:
        result=connection.execute(
            text("update tasks set completed = :completed where id=:id returning *"),
            {"completed":task.completed,"id":task_id}
        )    
        
        updated_task=result.mappings().one_or_none()
        
        if updated_task is None:
            raise HTTPException(status_code=404,detail="Task not found.")
        
        return dict(updated_task)
    
@app.delete("/tasks/{task_id}")
def delete_task(task_id:int):
    with engine.begin() as connection:
        result=connection.execute(
            text("""delete from tasks where id=:id
                 returning *"""),
            {"id":task_id}
        )
        
        deleted_task=result.mappings().one_or_none()
        
        if deleted_task is None:
            raise HTTPException(status_code=404,detail="Task not found.")
        
        return dict(deleted_task)