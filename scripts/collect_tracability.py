""" This is going to the file that runs last, this should gather the data from the diffrent python version runs and os runs. It should collect that data from the results.json file. This should run last in CI jobs"""
from dataclasses import dataclass
from pathlib import Path
import unittest

REQUIREMENTS = {


        "F-01": {
            "function": "floats",
            "priority": "N/A",
            "expected": "expected output",
            },
        }



@dataclass
class TestInfo:
    meta: dict
    id : str
    desc : str


def collect_traced_tests(start_dir = "tests") -> list[TestInfo]:

    suite = unittest.defaultTestLoader.discover(start_dir)

    def walk(test_items):
        if(isinstance(test_items,unittest.TestSuite)):
            for sub in test_items:
                yield from walk(sub)
        else:
            method = getattr(test_items,test_items._testMethodName)
            doc_string = method.__doc__
            meta = getattr(method,"_trace",None)
            if meta:
                yield TestInfo(meta=meta, id=test_items.id(), desc=doc_string)

    return list(walk(suite))


def write_out_table():
    lines = ["# Traceability Matrix",
             "",
             "| Feature ID | Function | Priority | Test Case | Test ID | Expected Outcome | Result |",
             "| :--- | :--- | :--- | :--- | :--- | :--- | :--- | ",
             ]
    try:
        test_cases_info = collect_traced_tests()
        for test_case in sorted(test_cases_info, key= lambda t: t.meta["feature_id"]):
            feature_id = test_case.meta["feature_id"]
            lines.append(f"| {feature_id} | {REQUIREMENTS[feature_id]["function"]} | {REQUIREMENTS[feature_id]["priority"]} | {" ".join(test_case.desc.split())} | {test_case.meta["test_id"]} | {REQUIREMENTS[feature_id]["expected"]} ||")
        Path("documents/traceability_matrix.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    except KeyError as e:
        raise KeyError(
                f"The key {e} does not exist... please check the REQUIREMENTS dictionary so that the feature_id from the test case is idenetical to the key in REQUIREMENTS"
                ) from None 





if __name__ == "__main__" :
    write_out_table()






