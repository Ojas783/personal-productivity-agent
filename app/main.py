# app/main.py

from fastapi import FastAPI

from .database import Base, engine
from .routes import router

# Create all database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Personal Productivity Agent",
    version="1.0.0"
)

app.include_router(router)


@app.get("/")
def home():
    return {
        "message": "Personal Productivity Agent Backend Running"
    }