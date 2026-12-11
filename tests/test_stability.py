import hashlib
import json
import math
import pickle
import unittest
from pathlib import Path

from parameterized import parameterized, parameterized_class

from utils.trace import trace


class TestStabilityCase(unittest.TestCase):
    """
    A test case for the mathematical value PI to check if it is table under pickle
    """

    def setUp(self):
        """
        A setup function that gets called internally within the unittest.TestCase construct so that values are available in the test function.
        """

        self.protocol = 4

    @parameterized.expand(
        [
            ("float", math.pi),
            ("float", 0.0),
            ("float", -0.0),
            ("float", "nan"),
            ("float", "inf"),
            ("float", "-inf"),
            # Expand with more cases.
        ]
    )
    @trace("test", "test")
    def test_float_stability(self, name, data):
        """
        Function that runs the stability test on pickle
        """
        data1 = self.sha256_pickle(data)
        data2 = self.sha256_pickle(data)

        self.assertEqual(data1, data2)

        # Fix this later with different operative systems and python versions so it gets added to the results.json file
        dict = {}

        if Path("results.json").exists():
            with open("results.json", "w") as file:
                json.dump(dict, file)

        else:
            with open("results.json", "w") as file:
                json.dump(dict, file)

    def sha256_pickle(self, value: float, protocol: int | None = None) -> str:
        if protocol is None:
            protocol = self.protocol
        data = pickle.dumps(value, protocol=protocol)
        return hashlib.sha256(data).hexdigest()


if __name__ == "__main__":
    unittest.main()
