import json
from os import scandir
from pathlib import Path

if __name__ == "__main__":
    this_dir = Path(__file__).resolve().parent
    file_path = this_dir / "results.json"

    with open(file_path, "r") as file:
        data = json.load(file)

    print(data)
