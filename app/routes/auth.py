from fastapi import APIRouter, status

from app.schemas.user import UserRegister, UserResponse , UserLogin
from app.services.user_service import register_user, login_user


router = APIRouter()


@router.post(
    "/register",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED
)
def register(user_data: UserRegister):
    return register_user(user_data)

@router.post("/login")
def login(user_data: UserLogin):
    return login_user(user_data)