from app.tools.registry import TOOLS


class FinanceExecutor:

    @staticmethod
    def execute(
        intent,
        data,
        agent_result,
    ):

        tool = TOOLS["finance"]

        # ==========================
        # ADD EXPENSE
        # ==========================
        if intent == "ADD_EXPENSE":

            result = tool.add_expense(
                amount=data["amount"],
                category=data["category"],
                description=data["description"]
            )

            return result["message"]

        # ==========================
        # ADD INCOME
        # ==========================
        elif intent == "ADD_INCOME":

            result = tool.add_income(
                amount=data["amount"],
                category=data["category"],
                description=data["description"]
            )

            return result["message"]

        # ==========================
        # GET TRANSACTIONS
        # ==========================
        elif intent == "GET_TRANSACTIONS":

            transactions = tool.get_transactions()

            if not transactions:
                return "Belum ada transaksi."

            text = []

            for item in transactions:

                text.append(
                    f"{item.type.upper()} | Rp{item.amount:,.0f} | {item.category} | {item.description}"
                )

            return "\n".join(text)

        return agent_result["response"]