from fastapi import HTTPException, status

from app.database import users_collection
from app.models.user import create_user_document
from app.security.password import hash_password, verify_password
from app.security.jwt import create_access_token
from datetime import datetime, timezone
from bson import ObjectId
import math


def register_user(user_data):
    existing_user = users_collection.find_one({
        "email": user_data.email
    })

    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Email already registered"
        )

    hashed_password = hash_password(user_data.password)

    user_document = create_user_document(
        first_name=user_data.first_name,
        last_name=user_data.last_name,
        email=user_data.email,
        phone=user_data.phone,
        city=user_data.city,
        age=user_data.age,
        user_type="client",
        hashed_password=hashed_password,
    )

    result = users_collection.insert_one(user_document)

    return {
        "id": str(result.inserted_id),
        "first_name": user_document["first_name"],
        "last_name": user_document["last_name"],
        "email": user_document["email"],
        "phone": user_document["phone"],
        "city": user_document["city"],
        "age": user_document["age"],
        "type": user_document["type"],
    }

def login_user(user_data):
    user = users_collection.find_one({
        "email": user_data.email
    })

    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password"
        )

    if user["is_deleted"]:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Account is inactive"
        )

    if not verify_password(
        user_data.password,
        user["password"]
    ):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password"
        )

    access_token = create_access_token(
        str(user["_id"])
    )

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }


def create_user_by_admin(user_data):
    existing_user = users_collection.find_one({
        "email": user_data.email
    })

    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Email already registered",
        )

    hashed_password = hash_password(user_data.password)

    user_document = create_user_document(
        first_name=user_data.first_name,
        last_name=user_data.last_name,
        email=user_data.email,
        phone=user_data.phone,
        city=user_data.city,
        age=user_data.age,
        user_type=user_data.type,
        hashed_password=hashed_password,
    )

    result = users_collection.insert_one(user_document)

    return {
        "id": str(result.inserted_id),
        "first_name": user_document["first_name"],
        "last_name": user_document["last_name"],
        "email": user_document["email"],
        "phone": user_document["phone"],
        "city": user_document["city"],
        "age": user_document["age"],
        "type": user_document["type"],
    }


def get_users(
    page: int,
    limit: int,
    age: int | None = None,
    city: str | None = None,
    user_type: str | None = None,
    first_name: str | None = None,
    last_name: str | None = None,
    email: str | None = None,
):
    filters = {
        "is_deleted": False
    }

    if age is not None:
        filters["age"] = age

    if city:
        filters["city"] = city

    if user_type:
        filters["type"] = user_type

    if first_name:
        filters["first_name"] = first_name

    if last_name:
        filters["last_name"] = last_name

    if email:
        filters["email"] = email

    total = users_collection.count_documents(filters)

    skip = (page - 1) * limit

    users = list(
        users_collection
        .find(filters)
        .skip(skip)
        .limit(limit)
    )

    formatted_users = []

    for user in users:
        formatted_users.append({
            "id": str(user["_id"]),
            "first_name": user["first_name"],
            "last_name": user["last_name"],
            "email": user["email"],
            "phone": user["phone"],
            "city": user["city"],
            "age": user["age"],
            "type": user["type"],
        })

    total_pages = math.ceil(total / limit)

    return {
        "page": page,
        "limit": limit,
        "total": total,
        "total_pages": total_pages,
        "users": formatted_users,
    }


def update_my_profile(current_user, user_data):
    update_data = user_data.model_dump(exclude_unset=True)

    if "email" in update_data:
        existing_user = users_collection.find_one({
            "email": update_data["email"],
            "_id": {"$ne": current_user["_id"]},
        })

        if existing_user:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Email already registered",
            )

    if "password" in update_data:
        update_data["password"] = hash_password(
            update_data["password"]
        )

    update_data["updated_at"] = datetime.now(timezone.utc)

    users_collection.update_one(
        {"_id": current_user["_id"]},
        {"$set": update_data},
    )

    updated_user = users_collection.find_one({
        "_id": current_user["_id"]
    })

    return {
        "id": str(updated_user["_id"]),
        "first_name": updated_user["first_name"],
        "last_name": updated_user["last_name"],
        "email": updated_user["email"],
        "phone": updated_user["phone"],
        "city": updated_user["city"],
        "age": updated_user["age"],
        "type": updated_user["type"],
    }


def update_user_by_admin(user_id: str, user_data):
    if not ObjectId.is_valid(user_id):
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found",
        )

    user = users_collection.find_one({
        "_id": ObjectId(user_id),
        "is_deleted": False,
    })

    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found",
        )

    update_data = user_data.model_dump(exclude_unset=True)

    if "email" in update_data:
        existing_user = users_collection.find_one({
            "email": update_data["email"],
            "_id": {"$ne": ObjectId(user_id)},
        })

        if existing_user:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Email already registered",
            )

    if "password" in update_data:
        update_data["password"] = hash_password(
            update_data["password"]
        )

    update_data["updated_at"] = datetime.now(timezone.utc)

    users_collection.update_one(
        {"_id": ObjectId(user_id)},
        {"$set": update_data},
    )

    updated_user = users_collection.find_one({
        "_id": ObjectId(user_id)
    })

    return {
        "id": str(updated_user["_id"]),
        "first_name": updated_user["first_name"],
        "last_name": updated_user["last_name"],
        "email": updated_user["email"],
        "phone": updated_user["phone"],
        "city": updated_user["city"],
        "age": updated_user["age"],
        "type": updated_user["type"],
    }



def delete_user(user_id: str):
    if not ObjectId.is_valid(user_id):
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found",
        )

    user = users_collection.find_one({
        "_id": ObjectId(user_id),
        "is_deleted": False,
    })

    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found",
        )

    users_collection.update_one(
        {"_id": ObjectId(user_id)},
        {
            "$set": {
                "is_deleted": True,
                "deleted_at": datetime.now(timezone.utc),
                "updated_at": datetime.now(timezone.utc),
            }
        },
    )

    return {
        "message": "User deleted successfully"
    }


def get_user_statistics():
    active_users = users_collection.count_documents({
        "is_deleted": False
    })

    clients = users_collection.count_documents({
        "type": "client",
        "is_deleted": False,
    })

    admins = users_collection.count_documents({
        "type": "admin",
        "is_deleted": False,
    })

    deleted_users = users_collection.count_documents({
        "is_deleted": True
    })

    return {
        "active_users": active_users,
        "clients": clients,
        "admins": admins,
        "deleted_users": deleted_users,
    }