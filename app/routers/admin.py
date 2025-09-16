
import subprocess
from typing import List, Optional

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app import schemas
from app.models import user as user_model
from app.services import auth
from app.models.database import SessionLocal
from app.schemas.user import User

router = APIRouter()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("/users", response_model=List[User])
def read_users(
    db: Session = Depends(get_db),
    skip: int = 0,
    limit: int = 100,
    search: Optional[str] = None,
    is_active: Optional[bool] = None,
    current_user: schemas.user.User = Depends(auth.get_current_admin_user),
):
    """
    Retrieve users.
    - **skip**: number of users to skip
    - **limit**: number of users to return
    - **search**: search query
    - **is_active**: filter by active status
    """
    users = db.query(user_model.User)
    if search:
        users = users.filter(user_model.User.email.contains(search))
    if is_active is not None:
        users = users.filter(user_model.User.is_active == is_active)
    return users.offset(skip).limit(limit).all()


@router.post("/users/{id}/deactivate", response_model=User)
def deactivate_user(
    id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(auth.get_current_admin_user),
):
    """
    Deactivate a user.
    """
    db_user = db.query(user_model.User).filter(user_model.User.id == id).first()
    if not db_user:
        raise HTTPException(status_code=404, detail="User not found")
    db_user.is_active = False
    db.commit()
    db.refresh(db_user)
    return db_user


@router.get("/logs")
def get_celery_logs(current_user: schemas.user.User = Depends(auth.get_current_admin_user)):
    """
    Return last 10 Celery task logs.
    """
    logs = subprocess.check_output(["docker-compose", "logs", "celery"]).decode("utf-8")
    log_lines = logs.strip().split("\n")
    return log_lines[-10:]
