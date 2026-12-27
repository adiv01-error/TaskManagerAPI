from fastapi import FastAPI, HTTPException
from app.routes import router

app = FastAPI(
    title = "Task Manager API",
    description = "To manage daily tasks",
    version = "1.0.0" 
)

app.include_router(router) 
#app.include_router(router) registers all the endpoints defined inside routes.py 
# with our main FastAPI application.

@app.get('/')
def home():
    return{"message": "Welcome to Task Manager"}








