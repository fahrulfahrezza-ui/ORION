from app.services.finance_service import (
    add_transaction,
    get_all_transactions
)


class FinanceTool:

    def add_expense(
        self,
        user_id,
        amount,
        category,
        description=""
    ):

        transaction = add_transaction(
            user_id=user_id,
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


    def add_income(
        self,
        user_id,
        amount,
        category,
        description=""
    ):

        transaction = add_transaction(
            user_id=user_id,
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


    def get_transactions(self, user_id):

        return get_all_transactions(user_id)
