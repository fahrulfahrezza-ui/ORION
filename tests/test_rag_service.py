import os
import sys

sys.path.append(
    os.path.dirname(
        os.path.dirname(__file__)
    )
)

from app.services.rag_service import ask_rag


def main():

    answer = ask_rag(
        "Siapa pembuat FastAPI?"
    )

    print(answer)


if __name__ == "__main__":
    main()