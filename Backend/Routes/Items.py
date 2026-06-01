from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from Database import SessionLocal
from Models.Item import Item
from Utils.Security import get_curr_user

router = APIRouter(
    prefix = "/items",
    tags = ["Items"]
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/")
def create_item(
    item_code: str,
    name: str,
    opening_stock: int,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_curr_user)
):
    
    if current_user["role"] != "admin":
        raise HTTPException(status_code=403, detail="You are not allowed to perform this action.")
    
    if opening_stock < 0:
        raise HTTPException(status_code=400, detail="Opening stock cannot be negative.")
    
    item = Item(
        item_code = item_code,
        name = name,
        opening_stock = opening_stock
    )

    db.add(item)
    db.commit()

    return {"message": "Item created successfully."}