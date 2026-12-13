import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

class TrackingTestResult(unittest.TextTestResult):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.outcomes = {}

    def addSuccess(self, test):
        super().addSuccess(test)
        self.outcomes[test.id()] = "Pass"

    def addFailure(self, test, err):
        super().addFailure(test, err)
        self.outcomes[test.id()] = "Fail"

    def addError(self, test, err):
        super().addError(test, err)
        self.outcomes[test.id()] = "Error"

    def addSkip(self, test, reason):
        super().addSkip(test, reason)
        self.outcomes[test.id()] = "Skipped"


def main():
    output_file = sys.argv[1] if len(sys.argv) > 1 else "documents/results/test_results.json"
    pattern = sys.argv[2] if len(sys.argv) > 2 else "test*.py"

    suite = unittest.defaultTestLoader.discover(start_dir="tests", pattern=pattern)
    runner = unittest.TextTestRunner(verbosity=2, resultclass=TrackingTestResult)
    result = runner.run(suite)
    assert isinstance(result, TrackingTestResult)

    out_path = Path(output_file)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(
        json.dumps(result.outcomes, indent=2),
        encoding="utf-8",
    )

    # Return non-zero exit code on failure so GitHub Actions still marks the job as failed
    sys.exit(0 if result.wasSuccessful() else 1)
if __name__ == "__main__":
    main()
