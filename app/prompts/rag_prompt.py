def build_rag_prompt(question: str, context: str) -> str:
    """
    Membuat prompt RAG untuk dikirim ke LLM.
    """

    return f"""
Kamu adalah ORION, AI Assistant pribadi.

Jawablah pertanyaan HANYA berdasarkan context yang diberikan.

Jika jawabannya tidak ada di context,
katakan dengan jujur bahwa informasi tidak ditemukan.

====================
CONTEXT
====================

{context}

====================
PERTANYAAN
====================

{question}

====================
JAWABAN
====================
"""