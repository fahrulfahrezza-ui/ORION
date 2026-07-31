import os
import sys

sys.path.append(
    os.path.dirname(
        os.path.dirname(__file__)
    )
)

from app.chunking.chunk_service import split_text


text = """
Lorem ipsum dolor sit amet.
""" * 200


chunks = split_text(text)

print("Jumlah chunk:", len(chunks))

for i, chunk in enumerate(chunks):

    print("=" * 30)
    print(i + 1)
    print(len(chunk))