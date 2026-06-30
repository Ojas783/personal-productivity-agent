# app/crud.py

from sqlalchemy.orm import Session

from . import models, schemas


# --------------------------------------------------
# CREATE USER
# --------------------------------------------------

def create_user(db: Session, user: schemas.UserCreate):
    db_user = models.User(
        username=user.username,
        email=user.email,
        password=user.password
    )

    db.add(db_user)
    db.commit()
    db.refresh(db_user)

    return db_user


# --------------------------------------------------
# GET USER BY EMAIL
# --------------------------------------------------

def get_user_by_email(db: Session, email: str):
    return db.query(models.User).filter(
        models.User.email == email
    ).first()


# --------------------------------------------------
# CREATE TASK
# --------------------------------------------------

def create_task(db: Session, task: schemas.TaskCreate):

    db_task = models.Task(
        title=task.title,
        description=task.description,
        priority=task.priority,
        category=task.category,
        due_date=task.due_date
    )

    db.add(db_task)
    db.commit()
    db.refresh(db_task)

    return db_task


# --------------------------------------------------
# GET ALL TASKS
# --------------------------------------------------

def get_tasks(db: Session):
    return db.query(models.Task).all()


# --------------------------------------------------
# GET TASK BY ID
# --------------------------------------------------

def get_task(db: Session, task_id: int):
    return db.query(models.Task).filter(
        models.Task.id == task_id
    ).first()


# --------------------------------------------------
# UPDATE TASK
# --------------------------------------------------

def update_task(db: Session, task_id: int, task: schemas.TaskCreate):

    db_task = get_task(db, task_id)

    if not db_task:
        return None

    db_task.title = task.title
    db_task.description = task.description
    db_task.priority = task.priority
    db_task.category = task.category
    db_task.due_date = task.due_date

    db.commit()
    db.refresh(db_task)

    return db_task


# --------------------------------------------------
# DELETE TASK
# --------------------------------------------------

def delete_task(db: Session, task_id: int):

    db_task = get_task(db, task_id)

    if not db_task:
        return None

    db.delete(db_task)
    db.commit()

    return db_task

def complete_task(db: Session, task_id: int):

    task = get_task(db, task_id)

    if not task:
        return None

    task.completed = True

    db.commit()
    db.refresh(task)

    return task