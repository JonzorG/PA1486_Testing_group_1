import json
import platform
from pathlib import Path


class FileWrite:
    """Handles storage of pickle test results in JSON format."""

    def write_file(self, test_type, data, data1, data2) -> None:
        """Store the results for the current execution environment"""
        os_name = platform.system().lower()  
        py_version = platform.python_version()

        path_to_results = Path("documents/results")/f"pickle_results_{os_name}_{py_version}.json"
        Path(path_to_results).parent.mkdir(parents=True, exist_ok=True)

        # Load existing test results if the file exists.
        if Path(path_to_results).exists():
            with open(path_to_results, "r", encoding="utf-8") as file:
                results = json.load(file)
        else:
            results = []

        # Find an existing entry matching the execution environment
        # and test type.
        for entry in results:
            if (
                entry["OS"] == platform.system()
                and entry["Python_version"] == platform.python_version()
                and entry["Test_type"] == test_type
            ):
                break

        else:
            # Create an entry if no matching entry was found.
            entry = {
                "OS": platform.system(),
                "Python_version": platform.python_version(),
                "Test_type": test_type,
                "Tests": []
            }

            results.append(entry)

        Id = len(entry["Tests"])
        entry["Tests"].append({
            "Id": Id,
            "Input": str(data),
            "Hash1": data1,
            "Hash2": data2,
            "Passed": data1 == data2
        })

        # Write the updated results to the JSON file.
        with open(path_to_results, "w", encoding="utf-8") as file:
            json.dump(results, file, indent=4)
