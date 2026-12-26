from pathlib import Path


def read_text_file(file_path):
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError("Requested file does not exist")

    if not path.is_file():
        raise ValueError("Path must point to a file")

    return path.read_text(encoding="utf-8")
