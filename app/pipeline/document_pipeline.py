import os

from app.parsers.pdf_parser import read_pdf
from app.parsers.docx_parser import read_docx
from app.parsers.txt_parser import read_txt

from app.chunking.chunk_service import split_text
from app.vectorstore.vector_service import add_document


class DocumentPipeline:

    @staticmethod
    def ingest(file_path: str):

        extension = os.path.splitext(file_path)[1].lower()

        if extension == ".pdf":
            text = read_pdf(file_path)

        elif extension == ".docx":
            text = read_docx(file_path)

        elif extension == ".txt":
            text = read_txt(file_path)

        else:
            raise ValueError(
                f"Format {extension} belum didukung."
            )

        chunks = split_text(text)

        for index, chunk in enumerate(chunks):

            add_document(
                document_id=f"{os.path.basename(file_path)}_{index}",
                text=chunk,
                metadata={
                    "source": file_path,
                    "chunk": index
                }
            )

        return len(chunks)