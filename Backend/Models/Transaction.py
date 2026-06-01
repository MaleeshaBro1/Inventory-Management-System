from sqlalchemy import Column, Integer, String,  DateTime, ForeignKey
from sqlalchemy.sql import func
from Database import Base

class StockTransaction(Base):
    __tablename__= "stock_transactions"

    id = Column(Integer, primary_key=True, index= True)
    item_id = Column(Integer,ForeignKey("items.id"), nullable=False)
    type = Column(String, nullable=False)
    quantity = Column(Integer, nullable=False)
    reference = Column(String, nullable=True)
    user_id = Column(Integer,ForeignKey("users.id"), nullable=False)

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )