import os
import sys

sys.path.append(
    os.path.dirname(
        os.path.dirname(__file__)
    )
)

from app.rag.context_builder import build_context


def main():

    context = build_context(
        "Siapa pembuat FastAPI?"
    )

    print("=" * 40)
    print(context)
    print("=" * 40)


if __name__ == "__main__":
    main()