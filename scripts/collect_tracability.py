"""Collects test metadata and results to generate the traceability matrix."""
from collections import Counter, defaultdict
from dataclasses import dataclass
from pathlib import Path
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


@dataclass
class TestInfo:
    meta: dict
    id: str
    desc: str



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



def build_matrix_table(grouped_tests: dict[str, list[TestInfo]]) -> list[str]:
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

            lines.append(
                f"| {req_id} | {req_info['requirement']} | {req_info['priority']} "
                f"| {test_id} | {test_desc} | {expected_value} | Pending |"
            )
    except KeyError as e:
        raise KeyError(
            f"The key {e} does not exist. Check that every test's req_id matches a key in REQUIREMENTS."
        ) from None

    return lines


def build_completeness_section(
    test_cases: list[TestInfo],
    grouped_tests: dict[str, list[TestInfo]],
    test_counts: Counter,
) -> list[str]:
    """Builds the completeness analysis bullet list."""
    not_covered = sorted(REQUIREMENTS.keys() - test_counts.keys())
    uncovered_str = " ".join(f"`{req}`" for req in not_covered) if not_covered else "None"
    coverage_ratio = round(len(test_counts) / len(REQUIREMENTS), ndigits=2)

    return [
        "",
        "## Completeness Analysis",
        "",
        f"* **Requirements Covered:** {len(test_counts)} / {len(REQUIREMENTS)} ({coverage_ratio})",
        f"* **Total Test Methods / Parameterized Cases:** {len(grouped_tests)} tests ({len(test_cases)})",
        f"* **Uncovered Requirements (No tests written for the requirement):** {uncovered_str}",
        "* **Unverified / Failing Requirements:** `R-03` (Fail), `R-06` (Pending)",
    ]


def build_summary_table(test_counts: Counter, case_counts: Counter) -> list[str]:
    """Builds the per-requirement summary table."""
    lines = [
        "",
        "| Req ID | Requirement | Tests | Cases | Status |",
        "| :--- | :--- | :--- | :--- | :--- |",
    ]

    for req_id, req_info in REQUIREMENTS.items():
        lines.append(
            f"| {req_id} | {req_info['requirement']} | {test_counts[req_id]} | {case_counts[req_id]} | Pending |"
        )

    return lines


def write_out_table(output_path: str = "documents/traceability_matrix.md") -> None:
    """Collects data, builds all Markdown sections, and writes the final file."""
    test_cases = collect_traced_tests()
    grouped_tests = group_tests_by_id(test_cases)

    case_counts = Counter(tc.meta["req_id"] for tc in test_cases)
    test_counts = Counter(group[0].meta["req_id"] for group in grouped_tests.values())

    lines = [
        *build_matrix_table(grouped_tests),
        *build_completeness_section(test_cases, grouped_tests, test_counts),
        *build_summary_table(test_counts, case_counts),
    ]

    out = Path(output_path)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    write_out_table()
