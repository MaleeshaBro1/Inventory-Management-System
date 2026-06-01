from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from Database import SessionLocal
from Services.Stock_Service import StockService

router = APIRouter(prefix="/transactions")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/")
def create_transaction(
    item_id: int,
    type: str,
    quantity: int,
    reference: str = "",
    db: Session = Depends(get_db)
):
    user_id = 1  # TEMP: replace with auth later

    StockService.add_transaction(
        db=db,
        item_id=item_id,
        tx_type=type,
        quantity=quantity,
        reference=reference,
        user_id=user_id
    )

    return {"message": "Transaction saved"}
