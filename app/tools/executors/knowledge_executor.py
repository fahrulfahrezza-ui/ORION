from app.tools.registry import TOOLS


class KnowledgeExecutor:

    @staticmethod
    def execute(
        intent,
        data,
        agent_result,
    ):

        tool = TOOLS["knowledge"]

        # ==========================
        # ADD KNOWLEDGE
        # ==========================
        if intent == "ADD_KNOWLEDGE":

            result = tool.add_knowledge(
                title=data["title"],
                content=data["content"],
                source=data.get(
                    "source",
                    "manual"
                )
            )

            return result["message"]

        # ==========================
        # GET KNOWLEDGE
        # ==========================
        elif intent == "GET_KNOWLEDGE":

            items = tool.get_knowledge()

            if not items:
                return "Belum ada knowledge."

            text = []

            for item in items:

                text.append(
                    f"[{item.id}] {item.title}\n{item.content}"
                )

            return "\n\n".join(text)

        # ==========================
        # SEARCH KNOWLEDGE
        # ==========================
        elif intent == "SEARCH_KNOWLEDGE":

            items = tool.search_knowledge(
                data["keyword"]
            )

            if not items:
                return "Knowledge tidak ditemukan."

            text = []

            for item in items:

                text.append(
                    f"[{item.id}] {item.title}\n{item.content}"
                )

            return "\n\n".join(text)

        # ==========================
        # DELETE KNOWLEDGE
        # ==========================
        elif intent == "DELETE_KNOWLEDGE":

            result = tool.delete_knowledge(
                data["knowledge_id"]
            )

            return result["message"]

        return agent_result["response"]