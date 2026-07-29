import os
import sys

sys.path.append(
    os.path.dirname(
        os.path.dirname(__file__)
    )
)

from app.embeddings.embedding_service import create_embedding


def main():

    text = """
    ORION adalah AI Assistant pribadi.
    """

    vector = create_embedding(text)

    print("Jumlah dimensi :", len(vector))

    print()

    print("5 nilai pertama :")

    print(vector[:5])


if __name__ == "__main__":
    main()