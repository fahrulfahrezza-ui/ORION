import os
import sys

sys.path.append(
    os.path.dirname(
        os.path.dirname(__file__)
    )
)

from app.services.parser_service import parse_file


def main():

    print("===== TEST PARSER =====")

    path = "sample_files/sample.txt"

    text = parse_file(path)

    print(text)


if __name__ == "__main__":
    main()