from pydantic import BaseModel, EmailStr, Field, field_validator, ConfigDict
from typing import Literal


class UserRegister(BaseModel):
    model_config = ConfigDict(extra="forbid")
    first_name: str
    last_name: str
    email: EmailStr
    phone: str
    city: str
    age: int = Field(..., ge=1, le=120)
    password: str = Field(..., min_length=8)    

    @field_validator("first_name", "last_name", "city")
    @classmethod
    def validate_not_empty(cls, value: str):
        if not value.strip():
            raise ValueError("Field must not be empty")
        return value.strip()


class UserCreateByAdmin(BaseModel):
    first_name: str
    last_name: str
    email: EmailStr
    phone: str
    city: str
    age: int = Field(..., ge=1, le=120)
    type: Literal["admin", "client"]
    password: str = Field(..., min_length=8)


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class UserResponse(BaseModel):
    id: str
    first_name: str
    last_name: str
    email: EmailStr
    phone: str
    city: str
    age: int
    type: Literal["admin", "client"]



class UserUpdateMe(BaseModel):
    model_config = ConfigDict(extra="forbid")
    first_name: str | None = None
    last_name: str | None = None
    email: EmailStr | None = None
    phone: str | None = None
    city: str | None = None
    age: int | None = Field(None, ge=1, le=120)
    password: str | None = Field(None, min_length=8)


class UserUpdateByAdmin(UserUpdateMe):
    type: Literal["admin", "client"] | None = None