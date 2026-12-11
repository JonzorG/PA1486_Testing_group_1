import json
from collections import defaultdict
from pathlib import Path


def json_data(filename="results.json"):
    this_dir = Path(__file__).resolve().parent
    file_path = this_dir / filename

    with open(file_path, "r") as file:
        return json.load(file)


def group_by_type_and_id(data):
    """
    Restructures data to:
    { test_type: { test_id: { "input": str, "envs": { (os, py_ver): hash_or_None } } } }
    """
    grouped = defaultdict(dict)

    for entry in data:
        test_type = entry["Test_type"]
        env = (entry["OS"], entry["Python_version"])

        for test in entry["Tests"]:
            test_id = test["Id"]
            if test_id not in grouped[test_type]:
                grouped[test_type][test_id] = {"input": test["Input"], "envs": {}}

            hash_val = test["Hash1"] if test["Passed"] else None
            grouped[test_type][test_id]["envs"][env] = hash_val

    return grouped


if __name__ == "__main__":
    data = json_data("results_mock.json")
    grouped = group_by_type_and_id(data)

    print(grouped)
