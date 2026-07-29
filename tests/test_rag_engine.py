import os
import sys

sys.path.append(
    os.path.dirname(
        os.path.dirname(__file__)
    )
)

from app.rag.rag_engine import build_rag


def main():

    prompt = build_rag(
        "Siapa pembuat FastAPI?"
    )

    print(prompt)


if __name__ == "__main__":
    main()