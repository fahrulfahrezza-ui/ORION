from app.services.finance_service import (
    add_transaction,
    get_all_transactions
)


def main():
    print("=== TEST FINANCE ===")

    transaction = add_transaction(
        transaction_type="expense",
        amount=18000,
        category="Makanan",
        description="Kopi"
    )

    print("✅ Transaksi berhasil ditambahkan!")
    print(transaction.id)
    print(transaction.amount)

    print("\n=== Semua Transaksi ===")

    transactions = get_all_transactions()

    for item in transactions:
        print(
            item.id,
            item.type,
            item.amount,
            item.category,
            item.description
        )


if __name__ == "__main__":
    main()