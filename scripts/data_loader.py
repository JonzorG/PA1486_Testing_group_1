import json
from collections import defaultdict
from pathlib import Path

DOCUMENTS_DIR = Path(__file__).resolve().parents[1] / "documents"


def json_data(filename="results.json"):
    """Load and parse a JSON file from the documents directory."""
    file_path = DOCUMENTS_DIR / filename

    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)


def group_by_type_and_id(data):
    """
    Restructures data to:
    { test_type: { test_id: { "input": str, "envs":
    { (os, py_ver): hash_or_None } } } }
    """
    grouped = defaultdict(dict)

    for entry in data:
        test_type = entry["Test_type"]
        env = (entry["OS"], entry["Python_version"])

        for test in entry["Tests"]:
            test_id = test["Id"]
            if test_id not in grouped[test_type]:
                grouped[test_type][test_id] = {
                    "input": test["Input"],
                    "envs": {},
                }

            hash_val = test["Hash1"] if test["Passed"] else None
            grouped[test_type][test_id]["envs"][env] = hash_val

    return grouped
