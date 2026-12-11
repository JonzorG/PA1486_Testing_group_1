import json
from collections import defaultdict
from pathlib import Path


def json_data():
    this_dir = Path(__file__).resolve().parent
    file_path = this_dir / "results.json"

    with open(file_path, "r") as file:
        return json.load(file)


def group_by_input(data):
    grouped = defaultdict(dict)

    for entry in data:
        env = (entry["OS"], entry["Python version"])
        for test in entry["Tests"]:
            hash_val = test["Hash1"] if test["Stable"] else None
            grouped[test["Hash1"]][env] = hash_val

    return grouped


if __name__ == "__main__":
    data = json_data()
    grouped = group_by_input(data)

    print(grouped)
