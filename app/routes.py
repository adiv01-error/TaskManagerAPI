from fastapi import APIRouter, HTTPException
from app.schemas import TaskCreate

router = APIRouter()

tasks = []

@router.post("/tasks")
def create_task(task: TaskCreate):

    new_task = {
        "id": len(tasks) + 1,
        "title": task.title,
        "description": task.description,
        "status": task.status,
        "priority": task.priority
    }

    tasks.append(new_task)

    return{
        "message": "Task created succesfully",
        "task": new_task
    }

@router.get("/tasks")
def get_all_task():
    return {"tasks": tasks}

@router.get("/tasks/{task_id}")
def get_task(task_id: int):

    for task in tasks:
        if task["id"] == task_id:
            return{
                "task": task
            }
    return{" Task not found"}

@router.put("/tasks/{tasks_id}")
def updated_task(task_id: int, updated_taks: TaskCreate):

    for index, task in enumerate(tasks):
        if task["id"] == task_id:

            task[index]= {

                "id": task_id,
                "title": updated_task.title,
                "description": updated_task.description,
                "status": updated_task.status,
                "priority": updated_task.priority
            }

            return{
                "message": "Task updated successfully",
                "task": tasks[index]
            }

    raise HTTPException(status_code=404, detail="Task not found")

@router.delete('/tasks{task_id}')
def delete_task(task_id: int):
    for index, task in enumerate(task):
        if task["id"] == task_id:
            delete_task = tasks.pop(index)

            return{
                "message": "Task is Deleted",
                "task": delete_task
            }

    raise HTTPException(
        status_code = 404,
        detail = "Task not found"
    )

        