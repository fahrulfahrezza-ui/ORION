import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from app.services.file_service import (
    add_file,
    get_files,
    remove_file
)


def main():

    print("===== TEST FILE =====")

    item = add_file(
        filename="contoh.pdf",
        filepath="uploads/contoh.pdf",
        filetype="pdf"
    )

    print("Tambah:", item.filename)

    print("\nDaftar File:")

    files = get_files()

    for f in files:
        print(f.id, "-", f.filename)

    remove_file(item.id)

    print("\nHapus berhasil.")


if __name__ == "__main__":
    main()