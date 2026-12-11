import json
from collections import defaultdict
from pathlib import Path


def json_data(filename="results.json"):
    this_dir = Path(__file__).resolve().parent
    file_path = this_dir / filename

    with open(file_path, "r") as file:
        return json.load(file)


def group_stability_by_id(data):
    grouped = {}
    """
    { test_id: { "input": str, "envs": { (os, py_ver): hash_or_None } } }
    """

    for entry in data:
        if entry.get("Test_type") != "Stability":
            continue

        env = (entry["OS"], entry["Python_version"])
        for test in entry["Tests"]:
            test_id = test["Id"]
            if test_id not in grouped:
                grouped[test_id] = {"input": test["Input"], "envs": {}}

            hash_val = test["Hash1"] if test["Stable"] else None
            grouped[test_id]["envs"][env] = hash_val

    return grouped


if __name__ == "__main__":
    data = json_data()
    grouped = group_stability_by_id(data)

    print(grouped)
