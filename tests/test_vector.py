import os
import sys

sys.path.append(
    os.path.dirname(
        os.path.dirname(__file__)
    )
)

from app.vectorstore.vector_service import (
    add_document,
    get_document,
)


def main():

    add_document(
        document_id="doc001",
        text="ORION adalah AI Assistant pribadi.",
        metadata={
            "source": "manual"
        },
    )

    result = get_document("doc001")

    print(result)


if __name__ == "__main__":
    main()