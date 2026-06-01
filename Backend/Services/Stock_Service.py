from sqlalchemy.orm import Session
from Models.Item import Item
from Models.Transaction import StockTransaction


INCOMING = ["GRN", "RETURN"]
OUTGOING = ["INVOICE", "TRANSFER", "DAMAGE"]

class StockService:

    @staticmethod
    def get_current_stock(db: Session, item_id: int) -> int:
        item = db.query(Item).filter(Item.id == item_id).first()
        if not item:
            raise Exception("Item not found")

        incoming = db.query(StockTransaction)\
            .filter(
                StockTransaction.item_id == item_id,
                StockTransaction.type.in_(INCOMING)
            )\
            .with_entities(function.sum(StockTransaction.quantity))\
            .scalar() or 0

        outgoing = db.query(StockTransaction)\
            .filter(
                StockTransaction.item_id == item_id,
                StockTransaction.type.in_(OUTGOING)
            )\
            .with_entities(function.sum(StockTransaction.quantity))\
            .scalar() or 0

        return item.opening_stock + incoming - outgoing


    @staticmethod
    def validate_transaction(db, item_id, tx_type, quantity):
        if quantity <= 0:
            raise Exception("Quantity must be positive")

        current_stock = StockService.get_current_stock(db, item_id)

        if tx_type in OUTGOING and current_stock - quantity < 0:
            raise Exception("Insufficient stock")

    @staticmethod
    def add_transaction(db, item_id, tx_type, quantity, reference, user_id):
        StockService.validate_transaction(db, item_id, tx_type, quantity)

        tx = StockTransaction(
            item_id=item_id,
            type=tx_type,
            quantity=quantity,
            reference=reference,
            user_id=user_id
        )

        db.add(tx)
        db.commit()


