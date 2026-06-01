from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from Database import SessionLocal
from Services.Stock_Service import StockService
from Models.Item import Item
from Utils.Security import get_curr_user

router = APIRouter(
    prefix = "/stock",
    tags = ["Stock"]
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/")
def get_stock(
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_curr_user)\
    
):
    
    items = db.query(Item).all()

    result = []
    for item in items:
        stock = StockService.get_current_stock(db, item.id)
        result.append({
            "item_code": item.item_code,
            "name": item.name,
            "current_stock": stock
        })

        return result
