""" This is going to the file that runs last, this should gather the data from the diffrent python version runs and os runs. It should collect that data from the results.json file. This should run last in CI jobs"""
from dataclasses import dataclass
from collections import Counter, defaultdict
from pathlib import Path
import unittest


# dict of Requirements that the tests should cover.
REQUIREMENTS = {
    "R-01": {
        "requirement": "Cross-OS Stability",
        "priority": "High",
    },
    "R-02": {
        "requirement": "Cross-Version Stability",
        "priority": "High",
    }, "R-03": {
        "requirement": "Floating-Point Accuracy",
        "priority": "High",
    },
    "R-04": {
        "requirement": "Recursive Data Structures",
        "priority": "Medium",
    },
    "R-05": {
        "requirement": "Other Sources of Variation",
        "priority": "Medium",
    },
    "R-06": {
        "requirement": "Correctness",
        "priority": "High",
    },
    "R-07": {
        "requirement": "OS Stability",
        "priority": "High",
    },
}

# dataclass that shows holds data from the function meta data
@dataclass
class TestInfo:
    meta: dict
    id : str
    desc : str


def collect_traced_tests(start_dir = "tests") -> list[TestInfo]:
    """ 
    Return: list[TestInfo]
    Param: start_dir : str
    
    This function collects all of the meta data from each test function.

    """
    suite = unittest.defaultTestLoader.discover(start_dir) # returns a tree of test suites
    def walk(test_items):
        if(isinstance(test_items,unittest.TestSuite)): # If test_item is another sweet, call walk again
            for sub in test_items:
                yield from walk(sub)
        else:
            method = getattr(test_items,test_items._testMethodName) # extract the metadata from each test case
            doc_string = method.__doc__ # get the doc string
            meta = getattr(method,"_trace",None) # get the data from the trace decorator
            if meta:
                yield TestInfo(meta=meta, id=test_items.id(), desc=doc_string.split("[with ")[0].strip()) # the meta data exists return the meta data

    return list(walk(suite)) 

def write_out_table():
    """
    This functions job is to creat the full traceability matrix by automating the generation.
    It takes all of meta data from the tests, test results and requirements to output a formatted Markdown file.
    """

    lines = ["# Traceability Matrix",
             "",
             "| Requiremnt ID | Requirement | Priority | Test ID | Test Case | Expected Outcome | Result |",
             "| :--- | :--- | :--- | :--- | :--- | :--- | :--- | ",
             ]
    try:
        test_cases_info = collect_traced_tests()
        grouped_tests = defaultdict(list)
        for test_case in test_cases_info:
                    grouped_tests[test_case.meta["test_id"]].append(test_case)

        for group in sorted(grouped_tests.values(), key=lambda g: (g[0].meta["req_id"], g[0].meta["test_id"])):
                first = group[0]
                req_id = first.meta["req_id"]
                test_id = first.meta["test_id"]
                test_desc = " ".join(first.desc.split())
                expected_value = first.meta["expected"]
                lines.append(
                    f"| {req_id} | {REQUIREMENTS[req_id]['requirement']} | {REQUIREMENTS[req_id]['priority']} | {test_id} | {test_desc} | {expected_value} | Pending |"
                )

    except KeyError as e:
                raise KeyError(
                    f"The key {e} does not exist... please check the REQUIREMENTS dictionary so that the req_id from the test case is idenetical to the key in REQUIREMENTS"
                ) from None

    case_counts = Counter(tc.meta["req_id"] for tc in test_cases_info)
    test_counts = Counter(group[0].meta["req_id"] for group in grouped_tests.values())

    not_covered_requirements = sorted(REQUIREMENTS.keys() - test_counts.keys())
    uncovered_str = " ".join(f"`{req}`" for req in not_covered_requirements) if not_covered_requirements else "None"

    lines.append(f"""

## Completeness Analysis

* **Requirements Covered:** {len(test_counts)} / {len(REQUIREMENTS)} ({round(len(test_counts)/len(REQUIREMENTS), ndigits=2)})
* **Total Test Methods / Parameterized Cases:** {len(grouped_tests)} tests ({len(test_cases_info)})
* **Uncovered Requirements (No tests written for the requirement):** {uncovered_str}
* **Unverified / Failing Requirements:** `R-03` (Fail), `R-06` (Pending)

                 """.strip())

    lines.append("""  
| Req ID | Requirement | Tests | Cases | Status |
| :--- | :--- | :--- | :--- | :--- |""")




    for  req_id in REQUIREMENTS:
        lines.append(f"| {req_id} | {REQUIREMENTS[req_id]["requirement"]} | {test_counts[req_id]} | {case_counts[req_id]} | Pending |")

    Path("documents/traceability_matrix.md").write_text("\n".join(lines) + "\n", encoding="utf-8")






if __name__ == "__main__" :
    write_out_table()






