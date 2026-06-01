from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from fastapi.security import OAuth2PasswordRequestForm
from Utils.Security import get_curr_user
from Database import SessionLocal
from Services.Auth_Services import AuthServ
from Services import Stock_Service

router = APIRouter(prefix="/auth", tags=["Auth"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/login")
def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)

):

    result = AuthServ.auth_user(
        db=db,
        username=form_data.username,
        password=form_data.password
    )

    if not result:
        raise HTTPException(status_code=401, detail="Invalid Credentials")

    return result

@router.get("/me")
def create_transaction(
    item_id: int,
    type: str,
    quantity: int,
    reference: str = "",
    current_user: dict = Depends(get_curr_user),
    db: Session = Depends(get_db)
):
    if current_user["role"] not in ["admin", "staff"]:
        raise HTTPException(status_code=403, detail="You are not allowed. Fuck Off")
    
    Stock_Service.add_transaction(
        db=db,
        item_id=item_id,
        tx_type=type,
        quantity=quantity,
        reference=reference,
        user_id=current_user["user_id"]
    )

    return {"message": "Transaction saved"}
