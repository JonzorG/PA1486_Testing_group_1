import json
import platform
from pathlib import Path

class FileWrite():
    def write_file(self, test_type, data, data1, data2) -> None:
        # Check if file exists
        if Path("documents/results.json").exists():
            with open("documents/results.json", "r") as file:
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
                "Tests": []
            }

            results.append(entry)

        Id = len(entry["Tests"])
        entry["Tests"].append({
            "Id": Id,
            "Input": str(data),
            "Hash1": data1,
            "Hash2": data2,
            "Stable": data1 == data2
        })

        with open("documents/results.json", "w") as file:
            json.dump(results, file, indent=4)
