from nicegui import ui
import httpx
import os
from dotenv import load_dotenv
from pathlib import Path

load_dotenv(Path(__file__).with_name(".env"))
base_url=os.getenv("base_url")

project_name=ui.input("Project Name")


@ui.page("/")
def home():
    ui.label("Dock")

    status=ui.select(
        options=["In-Progress","Completed","Blocked"],
        value="In-Progress",
        label="Status",
    )

    async def submit_project():
        payload={
            "project_name":project_name.value,
            "status":status.value
        }
        async with httpx.AsyncClient(base_url=base_url) as client:
            response=await client.post("/projects/",json=payload)
            
            response.raise_for_status()
            ui.notify(f"Backend received :{response.json()["status"]}")
            
    ui.button("Submit",on_click=submit_project)        
