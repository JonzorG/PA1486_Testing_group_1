import unittest
from collections import defaultdict

from data_loader import group_by_type_and_id, json_data


class TestPickleResults(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        data = json_data("results_mock.json")
        cls.grouped = group_by_type_and_id(data)

    # def test_internal_passes(self):
    #     """Check that every environment passed its own Stability/Correctness check."""
    #     for test_type, tests in self.grouped.items():
    #         for test_id, info in sorted(tests.items()):
    #             failed = [env for env, h in info["envs"].items() if h is None]
    #             label = f"[{test_type}] ID {test_id} ({info['input']})"
    #
    #             with self.subTest(test_type=test_type, id=test_id):
    #                 if failed:
    #                     print(f"FAIL {label} -> {failed}")
    #                     self.fail(f"{label} failed in: {failed}")
    #                 else:
    #                     print(f"PASS {label}")
    #         print()

    def test_os_consistency(self):
        """Matching hashed between differen OS"""
        failures = []

        for test_type, tests in self.grouped.items():
            for test_id, info in sorted(tests.items()):
                by_python = defaultdict(dict)
                for (os_name, py_ver), h in info["envs"].items():
                    if h is not None:
                        by_python[py_ver][os_name] = h

                for py_ver, os_hashes in sorted(by_python.items()):
                    if len(set(os_hashes.values())) > 1:
                        diffs = ", ".join(f"{os}={h[:8]}" for os, h in os_hashes.items())
                        failures.append(f"[{test_type}] ID {test_id} ({info['input']}) | Python {py_ver} -> {diffs}")

        if failures:
            self.fail("\n" + "\n".join(failures))

    def test_python_version_consistency(self):
        """Matching hashed between different python versions"""
        failures = []

        for test_type, tests in self.grouped.items():
            for test_id, info in sorted(tests.items()):
                by_os = defaultdict(dict)
                for (os_name, py_ver), h in info["envs"].items():
                    if h is not None:
                        by_os[os_name][py_ver] = h

                for os_name, py_hashes in sorted(by_os.items()):
                    if len(set(py_hashes.values())) > 1:
                        diffs = ", ".join(f"{ver}={h[:8]}" for ver, h in py_hashes.items())
                        failures.append(f"[{test_type}] ID {test_id} ({info['input']}) | {os_name} -> {diffs}")

        if failures:
            self.fail("\n" + "\n".join(failures))


if __name__ == "__main__":
    unittest.main(verbosity=0)
