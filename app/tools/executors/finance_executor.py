from app.tools.registry import TOOLS


class FinanceExecutor:

    @staticmethod
    def execute(
        user,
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
                user_id=user.id,
                amount=data["amount"],
                category=data["category"],
                description=data.get("description", "")
            )

            return result["message"]


        # ==========================
        # ADD INCOME
        # ==========================
        elif intent == "ADD_INCOME":

            result = tool.add_income(
                user_id=user.id,
                amount=data["amount"],
                category=data["category"],
                description=data.get("description", "")
            )

            return result["message"]


        # ==========================
        # GET TRANSACTIONS
        # ==========================
        elif intent == "GET_TRANSACTIONS":

            transactions = tool.get_transactions(
                user_id=user.id
            )

            if not transactions:
                return "Belum ada transaksi."

            text = []

            for item in transactions:

                text.append(
                    f"{item.type.upper()} | "
                    f"Rp{item.amount:,.0f} | "
                    f"{item.category} | "
                    f"{item.description or ''}"
                )

            return "\n".join(text)


        return agent_result["response"]
