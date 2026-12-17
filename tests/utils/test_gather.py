import json
import platform
from pathlib import Path


class FileWrite:
    def write_file(self, test_type, data, data1, data2) -> None:
        os_name = platform.system().lower()
        py_version = platform.python_version()
        path_to_results = (
            Path("documents/results") / f"pickle_results_{os_name}_{py_version}.json"
        )
        Path(path_to_results).parent.mkdir(parents=True, exist_ok=True)
        # Check if file exists
        if Path(path_to_results).exists():
            with open(path_to_results, "r", encoding="utf-8") as file:
                results = json.load(file)
        else:
            results = []

        # Check if combination of OS, Python version and test type already exists.
        for entry in results:
            if (
                entry["OS"] == platform.system()
                and entry["Python_version"] == platform.python_version()
                and entry["Test_type"] == test_type
            ):
                break

        else:
            entry = {
                "OS": platform.system(),
                "Python_version": platform.python_version(),
                "Test_type": test_type,
                "Tests": [],
            }

            results.append(entry)

        Id = len(entry["Tests"])
        entry["Tests"].append(
            {
                "Id": Id,
                "Input": str(data),
                "Hash1": data1,
                "Hash2": data2,
                "Passed": data1 == data2,
            }
        )

        with open(path_to_results, "w", encoding="utf-8") as file:
            json.dump(results, file, indent=4)
