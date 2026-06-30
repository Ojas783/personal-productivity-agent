# app/models.py

from sqlalchemy import Column, Integer, String, Boolean, DateTime
from datetime import datetime

from .database import Base

# --------------------------------------------------
# USER TABLE
# --------------------------------------------------

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    password = Column(String, nullable=False)


# --------------------------------------------------
# TASK TABLE
# --------------------------------------------------

class Task(Base):
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True, index=True)

    title = Column(String, nullable=False)

    description = Column(String, nullable=True)

    completed = Column(Boolean, default=False)

    priority = Column(String, default="Medium")

    category = Column(String, default="General")

    due_date = Column(DateTime, nullable=True)

    created_at = Column(DateTime, default=datetime.utcnow)