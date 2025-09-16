
from fastapi import APIRouter, Depends

from app import schemas
from app.services import auth
from app.schemas.user import User

router = APIRouter()


@router.get("/me", response_model=User)
def read_users_me(current_user: schemas.user.User = Depends(auth.get_current_user)):
    return current_user
