# app/database.py

# Import SQLAlchemy tools
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# --------------------------------------------------
# DATABASE CONFIGURATION
# --------------------------------------------------

# SQLite database file name
DATABASE_URL = "sqlite:///./productivity.db"

# Create the database engine
# check_same_thread=False is required for SQLite with FastAPI
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

# --------------------------------------------------
# SESSION CONFIGURATION
# --------------------------------------------------

# Each request gets its own database session
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

# --------------------------------------------------
# BASE CLASS FOR DATABASE TABLES
# --------------------------------------------------

# All database models (tables) will inherit from this
Base = declarative_base()

# --------------------------------------------------
# DATABASE DEPENDENCY
# --------------------------------------------------

# This function provides a database session
# to FastAPI routes and closes it automatically
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()