"""Collects test metadata and results to generate the traceability matrix."""
from collections import Counter, defaultdict
from dataclasses import dataclass
from pathlib import Path
import json
import sys
import unittest


REQUIREMENTS = {
    "R-01": {"requirement": "Cross-OS Stability", "priority": "High"},
    "R-02": {"requirement": "Cross-Version Stability", "priority": "High"},
    "R-03": {"requirement": "Floating-Point Accuracy", "priority": "High"},
    "R-04": {"requirement": "Recursive Data Structures", "priority": "Medium"},
    "R-05": {"requirement": "Other Sources of Variation", "priority": "Medium"},
    "R-06": {"requirement": "Correctness", "priority": "High"},
    "R-07": {"requirement": "OS Stability", "priority": "High"},
}

STATUS_PRIORITY = {
        "Error": 4,
        "Fail": 3,
        "Pending": 2,
        "Pass": 1,
        "Skipped": 0,
        }

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

@dataclass
class TestInfo:
    meta: dict
    id: str
    desc: str


def resolve_status(statuses: list[str]):
    """ Returns the highest-priority status from a list, defaulting to pending """
    if not statuses:
        return "Pending"
    return max(statuses, key=lambda s: STATUS_PRIORITY.get(s,0)) # scores each status of the tests

def load_test_outcomes(results_dir = "documents/results") -> dict[str,str]:
    merged : dict[str,str] = {}
    for path in Path(results_dir).rglob("test_results.json"):
        data = json.loads(path.read_text(encoding="utf-8"))
        for test_id, status in data.items():
            if test_id not in merged:
                merged[test_id] = status
            else:
                merged[test_id] = resolve_status([merged[test_id], status])

    return merged


def collect_traced_tests(start_dir: str = "tests") -> list[TestInfo]:
    """Collects @trace metadata from all discovered unittest methods."""
    suite = unittest.defaultTestLoader.discover(start_dir)

    def walk(test_items):
        if isinstance(test_items, unittest.TestSuite):
            for sub in test_items:
                yield from walk(sub)
        else:
            method = getattr(test_items, test_items._testMethodName)
            doc_string = method.__doc__ or ""
            meta = getattr(method, "_trace", None)
            if meta:
                desc = doc_string.split("[with ")[0].strip()
                yield TestInfo(meta=meta, id=test_items.id(), desc=desc)

    return list(walk(suite))


def group_tests_by_id(test_cases: list[TestInfo]) -> dict[str, list[TestInfo]]:
    """Groups parameterized test cases under their shared test_id."""
    grouped = defaultdict(list)
    for test_case in test_cases:
        grouped[test_case.meta["test_id"]].append(test_case)
    return grouped


def build_matrix_table(grouped_tests: dict[str, list[TestInfo]], outcomes : dict[str,str]) -> list[str]:
    """Builds the main traceability matrix table."""
    lines = [
        "# Traceability Matrix",
        "",
        "| Requirement ID | Requirement | Priority | Test ID | Test Case | Expected Outcome | Result |",
        "| :--- | :--- | :--- | :--- | :--- | :--- | :--- |",
    ]

    sorted_groups = sorted(
        grouped_tests.values(),
        key=lambda g: (g[0].meta["req_id"], g[0].meta["test_id"]),
    )

    try:
        for group in sorted_groups:
            first = group[0]
            req_id = first.meta["req_id"]
            test_id = first.meta["test_id"]
            test_desc = " ".join(first.desc.split())
            expected_value = first.meta["expected"]
            req_info = REQUIREMENTS[req_id]

            group_statuses = [outcomes.get(tc.id, "Pending") for tc in group]
            result = resolve_status(group_statuses)


            lines.append(
                f"| {req_id} | {req_info['requirement']} | {req_info['priority']} "
                f"| {test_id} | {test_desc} | {expected_value} | {result} |"
            )
    except KeyError as e:
        raise KeyError(
            f"The key {e} does not exist. Check that every test's req_id matches a key in REQUIREMENTS."
        ) from None

    return lines


def compute_requirement_statuses(
    test_cases: list[TestInfo],
    test_counts: Counter,
    outcomes: dict[str, str],
) -> dict[str, str]:
    """Computes the overall status for each requirement in REQUIREMENTS."""
    req_statuses: dict[str, str] = {}

    for req_id in REQUIREMENTS:
        if test_counts[req_id] == 0:
            req_statuses[req_id] = "Uncovered"
        else:
            statuses = [
                outcomes.get(tc.id, "Pending")
                for tc in test_cases
                if tc.meta["req_id"] == req_id
            ]
            req_statuses[req_id] = resolve_status(statuses)

    return req_statuses


def build_completeness_section(
    test_cases: list[TestInfo],
    grouped_tests: dict[str, list[TestInfo]],
    test_counts: Counter,
    req_statuses: dict[str, str],
) -> list[str]:
    """Builds the completeness analysis bullet list."""
    not_covered = sorted(REQUIREMENTS.keys() - test_counts.keys())
    uncovered_str = " ".join(f"`{req}`" for req in not_covered) if not_covered else "None"
    coverage_ratio = round(len(test_counts) / len(REQUIREMENTS), ndigits=2)

    unverified = [
        f"`{req_id}` ({req_statuses[req_id]})"
        for req_id in sorted(REQUIREMENTS)
        if req_id in test_counts and req_statuses[req_id] != "Pass"
    ]
    unverified_str = ", ".join(unverified) if unverified else "None"

    return [
        "",
        "## Completeness Analysis",
        "",
        f"* **Requirements Covered:** {len(test_counts)} / {len(REQUIREMENTS)} ({coverage_ratio})",
        f"* **Total Test Methods / Parameterized Cases:** {len(grouped_tests)} tests ({len(test_cases)})",
        f"* **Uncovered Requirements (No tests written for the requirement):** {uncovered_str}",
        f"* **Unverified / Failing Requirements:** {unverified_str}",
    ]

def build_summary_table(
    test_counts: Counter,
    case_counts: Counter,
    req_statuses: dict[str, str],
) -> list[str]:
    """Builds the per-requirement summary table."""
    lines = [
        "",
        "| Req ID | Requirement | Tests | Cases | Status |",
        "| :--- | :--- | :--- | :--- | :--- |",
    ]

    for req_id, req_info in REQUIREMENTS.items():
        lines.append(
            f"| {req_id} | {req_info['requirement']} | {test_counts[req_id]} | {case_counts[req_id]} | {req_statuses[req_id]} |"
        )

    return lines

def write_out_table(output_path: str = "documents/traceability_matrix.md") -> None:
    """Collects data, builds all Markdown sections, and writes the final file."""
    test_cases = collect_traced_tests()
    grouped_tests = group_tests_by_id(test_cases)

    case_counts = Counter(tc.meta["req_id"] for tc in test_cases)
    test_counts = Counter(group[0].meta["req_id"] for group in grouped_tests.values())
    outcomes = load_test_outcomes()
    req_statuses = compute_requirement_statuses(test_cases, test_counts, outcomes)

    lines = [
        *build_matrix_table(grouped_tests,outcomes),
        *build_completeness_section(test_cases, grouped_tests, test_counts, req_statuses),
        *build_summary_table(test_counts, case_counts, req_statuses),
    ]

    out = Path(output_path)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    write_out_table()
