from app.database.database import SessionLocal
from app.models.finance import Finance


def add_transaction(
    transaction_type: str,
    amount: float,
    category: str,
    description: str = ""
):
    db = SessionLocal()

    try:
        transaction = Finance(
            type=transaction_type,
            amount=amount,
            category=category,
            description=description
        )

        db.add(transaction)
        db.commit()
        db.refresh(transaction)

        return transaction

    finally:
        db.close()


def get_all_transactions():
    db = SessionLocal()

    try:
        return db.query(Finance).order_by(Finance.created_at.desc()).all()

    finally:
        db.close()  