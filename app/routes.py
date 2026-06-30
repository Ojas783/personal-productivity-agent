# app/routes.py

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from .database import get_db
from . import crud, schemas, ai_service

router = APIRouter()

# -------------------------------
# USER ROUTES
# -------------------------------

@router.post("/users", response_model=schemas.UserResponse)
def create_user(user: schemas.UserCreate, db: Session = Depends(get_db)):

    existing_user = crud.get_user_by_email(db, user.email)

    if existing_user:
        raise HTTPException(
            status_code=400,
            detail="Email already registered"
        )

    return crud.create_user(db, user)


# -------------------------------
# TASK ROUTES
# -------------------------------

@router.post("/tasks", response_model=schemas.TaskResponse)
def create_task(task: schemas.TaskCreate, db: Session = Depends(get_db)):
    return crud.create_task(db, task)


@router.get("/tasks", response_model=list[schemas.TaskResponse])
def get_tasks(db: Session = Depends(get_db)):
    return crud.get_tasks(db)


@router.get("/tasks/{task_id}", response_model=schemas.TaskResponse)
def get_task(task_id: int, db: Session = Depends(get_db)):

    task = crud.get_task(db, task_id)

    if task is None:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    return task


@router.put("/tasks/{task_id}", response_model=schemas.TaskResponse)
def update_task(
    task_id: int,
    task: schemas.TaskCreate,
    db: Session = Depends(get_db)
):

    updated_task = crud.update_task(db, task_id, task)

    if updated_task is None:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    return updated_task


@router.delete("/tasks/{task_id}")
def delete_task(task_id: int, db: Session = Depends(get_db)):

    deleted_task = crud.delete_task(db, task_id)

    if deleted_task is None:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    return {"message": "Task deleted successfully"}

@router.patch("/tasks/{task_id}/complete")
def complete_task(
    task_id: int,
    db: Session = Depends(get_db)
):

    task = crud.complete_task(db, task_id)

    if task is None:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    return task
@router.get("/ai/end-of-day-summary")
def end_of_day_summary(db: Session = Depends(get_db)):

    tasks = crud.get_tasks(db)

    summary = ai_service.generate_end_of_day_summary(tasks)

    return {
        "summary": summary
    }

@router.get("/ai/tomorrow-plan")
def tomorrow_plan(db: Session = Depends(get_db)):

    tasks = crud.get_tasks(db)

    plan = ai_service.generate_tomorrow_plan(tasks)

    return {
        "plan": plan
    }

@router.get("/ai/productivity-tips")
def productivity_tips(db: Session = Depends(get_db)):

    tasks = crud.get_tasks(db)

    tips = ai_service.generate_productivity_tips(tasks)

    return {
        "tips": tips
    }