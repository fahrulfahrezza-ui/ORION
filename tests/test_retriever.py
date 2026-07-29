import os
import sys

sys.path.append(
    os.path.dirname(
        os.path.dirname(__file__)
    )
)

from app.vectorstore.vector_service import add_document
from app.retriever.semantic_retriever import search


def main():

    documents = [
        (
            "doc001",
            "FastAPI dibuat oleh Sebastián Ramírez."
        ),
        (
            "doc002",
            "Python adalah bahasa pemrograman."
        ),
        (
            "doc003",
            "Jakarta adalah ibu kota Indonesia."
        ),
    ]

    for doc_id, text in documents:
        try:
            add_document(
                document_id=doc_id,
                text=text,
                metadata={
                    "source": "test"
                }
            )
        except Exception:
            pass

    result = search(
        "Siapa pembuat FastAPI?"
    )

    print(result)


if __name__ == "__main__":
    main()