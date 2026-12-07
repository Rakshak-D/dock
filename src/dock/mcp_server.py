import httpx
from mcp.server import MCPServer
from typing import Any
mcp=MCPServer("dock")

@mcp.tool(structured_output=True)
def get_pending_tasks()->dict[str,Any]:
    """Retrieve pending tasks from dock."""
    
    response=httpx.get(
        "http://127.0.0.1:8000/tasks/pending",
        timeout=10
    )
    
    response.raise_for_status()
    
    return {
        "tasks":response.json()
    }

@mcp.tool(structured_output=True)
def get_completed_tasks()->dict[str,Any]:
    """Retrieve completed tasks from dock."""
    
    response=httpx.get(
        "http://127.0.0.1:8000/tasks/completed",
        timeout=10
    )
    
    response.raise_for_status()
    
    return{
        "tasks":response.json()
    }

@mcp.tool(structured_output=True)
def get_projects()->dict[str,Any]:
    """Retrieve projects from dock."""

    response=httpx.get(
        "http://127.0.0.1:8000/projects",
        timeout=10
    )
    
    response.raise_for_status()
    
    return{
        "projects":response.json()
    }

@mcp.tool(structured_output=True)
def get_task_stats()->dict[str,Any]:
    """Retrieve task stats from dock."""
    
    response=httpx.get(
        "http://127.0.0.1:8000/stats",
        timeout=10
    )
    
    response.raise_for_status()
    
    return{
        "task_stats":response.json()
    }
    
@mcp.tool(structured_output=True)
def get_task(task_id:int)->dict[str,Any]:
    """Retrieve a task using its id from dock."""
    
    response=httpx.get(
        f"http://127.0.0.1:8000/tasks/{task_id}",
        timeout=10
    )    
    
    response.raise_for_status()
    
    return{
        "task":response.json()
    }
    
@mcp.tool(structured_output=True)
def get_project(project_id:int)->dict[str,Any]:
    """Retrieve a project using its id form dock."""
    
    response=httpx.get(
        f"http://127.0.0.1:8000/projects/{project_id}",
        timeout=10
    )    
    
    response.raise_for_status()
    
    return {
        "project":response.json()
    }

if __name__ == "__main__":
    mcp.run()    