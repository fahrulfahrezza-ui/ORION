from app.tools.registry import TOOLS
from app.services.chunk_service import ChunkService
from app.services.vector_service import VectorService
from app.rag.rag_engine import ask
from app.services.document_chunk_service import add_chunk
from app.services.embedding_service import EmbeddingService


class KnowledgeExecutor:

    @staticmethod
    def execute(
        user,
        intent,
        data,
        agent_result
    ):

        tool = TOOLS["knowledge"]

        # ==========================
        # ADD KNOWLEDGE
        # ==========================
        if intent == "ADD_KNOWLEDGE":

            result = tool.add_knowledge(
                user_id=user.id,
                title=data["title"],
                content=data["content"],
                source=data.get(
                    "source",
                    "manual"
                )
            )

            knowledge = result["knowledge"]

            VectorService.clear_knowledge(
                knowledge.id
            )

            chunks = ChunkService.split_text(
                knowledge.content
            )

            for i, chunk in enumerate(chunks):

                embedding = EmbeddingService.embed(
                    chunk
                )

                add_chunk(
                    knowledge_id=knowledge.id,
                    chunk_index=i,
                    content=chunk,
                    embedding=str(embedding)
                )

                VectorService.add(
                    knowledge_id=f"{knowledge.id}_{i}",
                    title=knowledge.title,
                    content=chunk,
                    user_id=user.id
                )

            return result["message"]

        # ==========================
        # GET KNOWLEDGE
        # ==========================
        elif intent == "GET_KNOWLEDGE":

            items = tool.get_knowledge(
                user_id=user.id
            )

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
                user_id=user.id,
                keyword=data["keyword"]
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
        # ASK KNOWLEDGE
        # ==========================
        elif intent == "ASK_KNOWLEDGE":

            return ask(
                question=data["question"],
                user_id=user.id
            )

        # ==========================
        # DELETE KNOWLEDGE
        # ==========================
        elif intent == "DELETE_KNOWLEDGE":

            knowledge_id = data["knowledge_id"]

            result = tool.delete_knowledge(
                user_id=user.id,
                knowledge_id=knowledge_id
            )

            if result["success"]:

                VectorService.delete(
                    knowledge_id
                )

            return result["message"]

        return agent_result["response"]
