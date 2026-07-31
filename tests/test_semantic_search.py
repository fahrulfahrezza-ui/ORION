import os
import sys

sys.path.append(
    os.path.dirname(
        os.path.dirname(__file__)
    )
)

from app.retriever.semantic_retriever import search

results = search(
    "Siapa pembuat FastAPI?"
)

print("=" * 50)

docs = results["documents"][0]

for i, doc in enumerate(docs, start=1):
    print(f"\nHASIL {i}")
    print("-" * 50)
    print(doc)