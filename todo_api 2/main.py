from fastapi import FastAPI
from todo_api.routes.tasks import router as tasks_router

app = FastAPI(
    title="To-Do API",
    description="Practice project for mastering FastAPI and Swagger UI",
    version="0.1.0",
)

app.include_router(tasks_router)
