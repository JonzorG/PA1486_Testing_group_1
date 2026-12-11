import unittest
from collections import defaultdict

from data_loader import group_by_type_and_id, json_data


class TestPickleResults(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        data = json_data("results_mock.json")
        cls.grouped = group_by_type_and_id(data)

    def test_internal_passes(self):
        """Check that every environment passed its own Stability/Correctness check."""
        for test_type, tests in self.grouped.items():
            for test_id, info in sorted(tests.items()):
                failed = [env for env, h in info["envs"].items() if h is None]
                label = f"[{test_type}] ID {test_id} ({info['input']})"

                with self.subTest(test_type=test_type, id=test_id):
                    if failed:
                        print(f"FAIL {label} -> {failed}")
                        self.fail(f"{label} failed in: {failed}")
                    else:
                        print(f"PASS {label}")
            print()


if __name__ == "__main__":
    unittest.main(verbosity=1)
