import os
import sys

sys.path.append(
    os.path.dirname(
        os.path.dirname(__file__)
    )
)

from app.services.document_service import ingest_pdf

jumlah = ingest_pdf(
    "sample_files/document.pdf"
)

print(f"Berhasil memasukkan {jumlah} chunk.")