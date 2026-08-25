from typing import Literal

from fastapi import APIRouter, Depends, Query, status

from app.schemas.user import UserCreateByAdmin, UserResponse , UserUpdateByAdmin , UserUpdateMe 
from app.security.auth import get_current_user, require_admin
from app.services.user_service import (
    create_user_by_admin,
    get_users,
    update_my_profile,
    update_user_by_admin,
    delete_user,
    get_user_statistics,
)


router = APIRouter(
    prefix="/users",
    tags=["Users"],
)


@router.get("/me")
def get_my_profile(
    current_user=Depends(get_current_user)
):
    return {
        "id": str(current_user["_id"]),
        "first_name": current_user["first_name"],
        "last_name": current_user["last_name"],
        "email": current_user["email"],
        "phone": current_user["phone"],
        "city": current_user["city"],
        "age": current_user["age"],
        "type": current_user["type"],
    }

@router.put("/me", response_model=UserResponse)
def update_my_information(
    user_data: UserUpdateMe,
    current_user=Depends(get_current_user),
):
    return update_my_profile(
        current_user,
        user_data,
    )

@router.get("/stats")
def get_statistics(
    current_admin=Depends(require_admin),
):
    return get_user_statistics()

@router.put("/{user_id}", response_model=UserResponse)
def update_user(
    user_id: str,
    user_data: UserUpdateByAdmin,
    current_admin=Depends(require_admin),
):
    return update_user_by_admin(
        user_id,
        user_data,
    )

@router.post(
    "",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_user(
    user_data: UserCreateByAdmin,
    current_admin=Depends(require_admin),
):
    return create_user_by_admin(user_data)


@router.get("")
def get_all_users(
    page: int = Query(1, ge=1),
    limit: int = Query(10, ge=1, le=100),
    age: int | None = Query(None, ge=1, le=120),
    city: str | None = None,
    type: Literal["admin", "client"] | None = None,
    first_name: str | None = None,
    last_name: str | None = None,
    email: str | None = None,
    current_admin=Depends(require_admin),
):
    return get_users(
        page=page,
        limit=limit,
        age=age,
        city=city,
        user_type=type,
        first_name=first_name,
        last_name=last_name,
        email=email,
    )

@router.delete("/{user_id}")
def remove_user(
    user_id: str,
    current_admin=Depends(require_admin),
):
    return delete_user(user_id)