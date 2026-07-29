import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from app.services.knowledge_service import (
    add_knowledge,
    get_knowledge,
    find_knowledge,
    remove_knowledge
)


def main():

    print("===== TEST KNOWLEDGE =====")

    # Tambah
    item = add_knowledge(
        title="Python",
        content="Python adalah bahasa pemrograman.",
        source="manual"
    )

    print("Tambah :", item.title)

    # Lihat semua
    print("\n===== SEMUA KNOWLEDGE =====")

    items = get_knowledge()

    for i in items:
        print(f"{i.id}. {i.title}")

    # Cari
    print("\n===== SEARCH =====")

    result = find_knowledge("Python")

    for i in result:
        print(f"{i.id}. {i.title}")

    # Hapus
    print("\n===== DELETE =====")

    success = remove_knowledge(item.id)

    print("Berhasil:", success)


if __name__ == "__main__":
    main()