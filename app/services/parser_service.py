import os

from app.parsers.pdf_parser import read_pdf
from app.parsers.docx_parser import read_docx
from app.parsers.txt_parser import read_txt


def parse_file(file_path: str):

    extension = os.path.splitext(file_path)[1].lower()

    if extension == ".pdf":
        return read_pdf(file_path)

    elif extension == ".docx":
        return read_docx(file_path)

    elif extension == ".txt":
        return read_txt(file_path)

    raise Exception(
        f"Format file tidak didukung: {extension}"
    )