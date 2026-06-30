# app/schemas.py

from pydantic import BaseModel
from datetime import datetime
from typing import Optional

# --------------------------------------------------
# USER SCHEMAS
# --------------------------------------------------

class UserCreate(BaseModel):
    username: str
    email: str
    password: str


class UserResponse(BaseModel):
    id: int
    username: str
    email: str

    class Config:
        from_attributes = True


# --------------------------------------------------
# TASK SCHEMAS
# --------------------------------------------------

class TaskCreate(BaseModel):
    title: str
    description: Optional[str] = None
    priority: str = "Medium"
    category: str = "General"
    due_date: Optional[datetime] = None


class TaskResponse(BaseModel):
    id: int
    title: str
    description: Optional[str]
    completed: bool
    priority: str
    category: str
    due_date: Optional[datetime]
    created_at: datetime

    class Config:
        from_attributes = True