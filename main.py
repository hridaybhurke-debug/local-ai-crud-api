
from fastapi import FastAPI
from database import engine, Base
import models
import crud
import ai

app = FastAPI(
    title="Local AI CRUD API",
    description="Backend with SQLite and Local AI",
    version="1.0.0"
)

Base.metadata.create_all(bind=engine)

app.include_router(crud.router)
app.include_router(ai.router)

@app.get("/")
def home():
    return {
        "message": "Welcome to Local AI CRUD API!",
        "status": "Running successfully"
    }

@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }
