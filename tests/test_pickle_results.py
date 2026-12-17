import unittest
from collections import defaultdict

from utils.trace import trace

from scripts.data_loader import group_by_type_and_id, json_data


class TestPickleResults(unittest.TestCase):
    """Verify pickle hash consistency across environments.

    Compares recorded hashes from results.json grouped by test type
    and test ID. Excludes any environment where the original test run
    failed.
    """

    @classmethod
    def setUpClass(cls):
        data = json_data()
        if not data:
            raise AssertionError(
                "No pickle_results_*.json file found in documents/results"
            )
        cls.grouped = group_by_type_and_id(data)

    @trace("R-01", "CO-01", "The hash should not change over different OS")
    def test_os_consistency(self):
        """Verify hashes match across operating systems.

        For each test type and ID, holds the Python version constant
        and compares hashes across all available operating systems.
        Environments with failed runs are ignored.

        Fails if any Python version produces more than one unique hash
        across operating systems, reporting all mismatches with a
        short (8-char) hash.
        """
        failures = []

        for test_type, tests in self.grouped.items():
            for test_id, info in sorted(tests.items()):
                by_python = defaultdict(dict)
                for (os_name, py_ver), h in info["envs"].items():
                    if h is not None:
                        by_python[py_ver][os_name] = h

                for py_ver, os_hashes in sorted(by_python.items()):
                    if len(set(os_hashes.values())) > 1:
                        diffs = ", ".join(
                            f"{os}={h[:8]}" for os, h in os_hashes.items()
                        )
                        failures.append(
                            f"[{test_type}] ID {test_id} ({info['input']}) |"
                            f" Python {py_ver} -> {diffs}"
                        )

        if failures:
            self.fail("\n" + "\n".join(failures))

    @trace(
        "R-02",
        "CP-01",
        "The hash should not change over different python versions",
    )
    def test_python_version_consistency(self):
        """Verify hashes match across Python versions.

        For each test type and ID, holds the operating system constant
        and compares hashes across all available Python versions.
        Environments with failed runs are ignored.

        Fails if any operating system produces more than one unique
        hash across Python versions, reporting all mismatches with a
        short (8-char) hash.
        """
        failures = []

        for test_type, tests in self.grouped.items():
            for test_id, info in sorted(tests.items()):
                by_os = defaultdict(dict)
                for (os_name, py_ver), h in info["envs"].items():
                    if h is not None:
                        by_os[os_name][py_ver] = h

                for os_name, py_hashes in sorted(by_os.items()):
                    if len(set(py_hashes.values())) > 1:
                        diffs = ", ".join(
                            f"{ver}={h[:8]}" for ver, h in py_hashes.items()
                        )
                        failures.append(
                            f"[{test_type}] ID {test_id} ({info['input']}) |"
                            f" {os_name} -> {diffs}"
                        )

        if failures:
            self.fail("\n" + "\n".join(failures))
