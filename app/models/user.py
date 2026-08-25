from datetime import datetime, timezone


def create_user_document(
    first_name: str,
    last_name: str,
    email: str,
    phone: str,
    city: str,
    age: int,
    user_type: str,
    hashed_password: str,
):
    now = datetime.now(timezone.utc)

    return {
        "first_name": first_name,
        "last_name": last_name,
        "email": email,
        "phone": phone,
        "city": city,
        "age": age,
        "type": user_type,
        "password": hashed_password,
        "is_deleted": False,
        "deleted_at": None,
        "created_at": now,
        "updated_at": now,
    }