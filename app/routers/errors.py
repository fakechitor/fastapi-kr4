from fastapi import APIRouter
from app.exceptions import CustomExceptionA, CustomExceptionB

router = APIRouter(prefix="/errors", tags=["errors (task 10.1)"])

_ITEMS = {1: "apple", 2: "banana", 3: "cherry"}


@router.get("/a")
def trigger_exception_a(fail: bool = True):
    """
    Raises CustomExceptionA (400) when fail=true (default).
    Pass ?fail=false to return a success response.
    """
    if fail:
        raise CustomExceptionA(detail="The required condition was not satisfied")
    return {"message": "No error raised"}


@router.get("/b/{item_id}")
def trigger_exception_b(item_id: int):
    """
    Returns the item if it exists, otherwise raises CustomExceptionB (404).
    Valid IDs: 1, 2, 3.
    """
    if item_id not in _ITEMS:
        raise CustomExceptionB(detail=f"Item with id={item_id} not found")
    return {"item_id": item_id, "item": _ITEMS[item_id]}
