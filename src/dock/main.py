from fastapi import FastAPI
from pydantic import BaseModel
from typing import Literal
from nicegui import ui as nicegui_ui
from . import ui as _ui_page

class Project(BaseModel):
    project_name:str
    status:Literal ["In-Progress","Completed","Blocked"]
app=FastAPI()

@app.post("/projects/",response_model=Project)
async def project_details(project:Project)->Project:
    return project 

nicegui_ui.run_with(app,mount_path="/ui")