from pydantic import BaseModel,Field,ConfigDict
from datetime import datetime,timezone

class TaskCreate(BaseModel):
    model_config=ConfigDict(str_strip_whitespace=True)
    title:str=Field(min_length=1,max_length=255)
    project_id:int|None=Field(default=None,gt=0)

    