from app.rag.rag_engine import ask


class ChatExecutor:

    @staticmethod
    def execute(
        message,
        agent_result,
    ):
        return ask(message)
