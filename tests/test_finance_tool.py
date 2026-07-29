from app.tools.finance_tool import FinanceTool


def main():
    tool = FinanceTool()

    result = tool.add_expense(
        amount=25000,
        category="Makanan",
        description="Ayam Geprek"
    )

    print(result)

    print("\n=== Semua Transaksi ===")

    transactions = tool.get_transactions()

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