from app.services.finance_service import (
    add_transaction,
    get_all_transactions
)


class FinanceTool:

    def add_expense(self, amount, category, description=""):
        transaction = add_transaction(
            transaction_type="expense",
            amount=amount,
            category=category,
            description=description
        )

        return {
            "success": True,
            "message": f"Pengeluaran Rp{amount:,.0f} berhasil dicatat.",
            "transaction_id": transaction.id
        }

    def add_income(self, amount, category, description=""):
        transaction = add_transaction(
            transaction_type="income",
            amount=amount,
            category=category,
            description=description
        )

        return {
            "success": True,
            "message": f"Pemasukan Rp{amount:,.0f} berhasil dicatat.",
            "transaction_id": transaction.id
        }

    def get_transactions(self):
        return get_all_transactions()