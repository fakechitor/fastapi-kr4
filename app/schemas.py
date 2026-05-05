from typing import Optional
from pydantic import BaseModel, EmailStr
from pydantic import conint, constr


# ---------- Task 9.1: Product schemas ----------

class ProductBase(BaseModel):
    title: str
    price: float
    count: int
    description: str


class ProductCreate(ProductBase):
    pass


class ProductOut(ProductBase):
    id: int

    model_config = {"from_attributes": True}


# ---------- Task 10.1: Error response schema ----------

class ErrorResponse(BaseModel):
    error: str
    detail: str
    status_code: int


# ---------- Task 10.2: User validation schema ----------

class User(BaseModel):
    username: str
    age: conint(gt=18)
    email: EmailStr
    password: constr(min_length=8, max_length=16)
    phone: Optional[str] = "Unknown"


# ---------- Tasks 11.x: In-memory user schemas ----------

class UserIn(BaseModel):
    username: str
    age: int


class UserOut(BaseModel):
    id: int
    username: str
    age: int
