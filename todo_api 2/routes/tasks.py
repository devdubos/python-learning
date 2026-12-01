# from fastapi import APIRouter, HTTPException, Query
# from todo_api.shemas import TaskCreate, TaskResponse

# router = APIRouter(prefix="/tasks", tags=["Tasks"])


# fake_db: list[dict] = [
#     {
#         "id": 1,
#         "title": "Learn FastAPI",
#         "description": "Test endpoints in Swagger UI",
#         "is_done": False,
#     }
# ]

        
# @router.get("/", response_model=list[TaskResponse], summary="Get all tasks")
# def get_tasks(
#     is_done: bool | None = Query(default=None, description="Filter by completion status"),
#     limit: int = Query(default=10, ge=1, le=100, description="Max number of tasks to return"),
# ):
#     results = fake_db
#     if is_done is not None:
#         results = [task for task in results if task["is_done"] == is_done]
#     return results[:limit]


# @router.get("/{task_id}", response_model=TaskResponse, summary="Get task by ID")
# def get_task(task_id: int):
#     for task in fake_db:
#         if task["id"] == task_id:
#             return task
#     raise HTTPException(status_code=404, detail="Task not found")


# @router.post("/", response_model=TaskResponse, status_code=201, summary="Create a new task")
# def create_task(task: TaskCreate):
#     new_id = max((t["id"] for t in fake_db), default=0) + 1
#     new_task = {"id": new_id, **task.model_dump()}
#     fake_db.append(new_task)
#     return new_task


# @router.delete("/{task_id}", status_code=204, summary="Delete a task")
# def delete_task(task_id: int):
#     for index, task in enumerate(fake_db):
#         if task["id"] == task_id:
#             fake_db.pop(index)
#             return
#     raise HTTPException(status_code=404, detail="Task not found") 
