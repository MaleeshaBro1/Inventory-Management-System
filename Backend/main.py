from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from Routes import Auth, Transactions
from Routes import Stock
from Routes import Items
from Database import engine, Base
from Models import User, Item, Transaction

app = FastAPI(title="Stock Management System")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(Auth.router)
app.include_router(Transactions.router)

Base.metadata.create_all(bind=engine)

app.include_router(Stock.router)
app.include_router(Items.router)

@app.get("/")
def health_check():
    return {"status": "ok"}
