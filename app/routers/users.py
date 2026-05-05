from itertools import count
from threading import Lock

from fastapi import APIRouter, HTTPException
from fastapi.responses import Response

from app.schemas import User, UserIn, UserOut

router = APIRouter(tags=["users"])

# ---------- In-memory storage (Tasks 11.x) ----------
db: dict[int, dict] = {}
_id_seq = count(start=1)
_id_lock = Lock()


def next_user_id() -> int:
    with _id_lock:
        return next(_id_seq)


# ---------- Task 10.2: Validate user data ----------

@router.post("/validate/user", tags=["validation (task 10.2)"])
def validate_user(user: User):
    """
    Accepts a JSON payload and validates it with the User Pydantic model.
    Returns 422 with a custom error body on validation failure (handled in main.py).
    """
    return {"message": "User is valid", "user": user.model_dump()}


# ---------- Tasks 11.x: In-memory CRUD ----------

@router.post("/users", response_model=UserOut, status_code=201)
def create_user(user: UserIn):
    user_id = next_user_id()
    db[user_id] = user.model_dump()
    return {"id": user_id, **db[user_id]}


@router.get("/users/{user_id}", response_model=UserOut)
def get_user(user_id: int):
    if user_id not in db:
        raise HTTPException(status_code=404, detail="User not found")
    return {"id": user_id, **db[user_id]}


@router.delete("/users/{user_id}", status_code=204)
def delete_user(user_id: int):
    if db.pop(user_id, None) is None:
        raise HTTPException(status_code=404, detail="User not found")
    return Response(status_code=204)
