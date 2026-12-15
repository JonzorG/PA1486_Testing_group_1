import hashlib
import math
import pickle
import unittest
from utils.recursive_data import (
    recursive_list,
    recursive_dict,
    mutual_recursion,
)
from utils.datastructures import (
    sets,
    dictionaries,
)
from utils.test_gather import FileWrite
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
            ("float", math.nan),
            ("float", math.inf),
            ("float", -math.inf),
            ("float", math.e),
            ("float", -math.e)
        ]
    )

    @trace(
        "R-03",
        "CF-02", 
        "The copies of the float object should be hash-identical after pickling."
    )
    def test_float_stability(self, name, data):
        """
        Function that runs the stability test on pickle
        """
        data1 = self.sha256_pickle(data)
        data2 = self.sha256_pickle(data)

        """Write to JSON file"""
        FileWrite.write_file(self, "Stability", data, data1, data2)

        self.assertEqual(data1, data2)



    @parameterized.expand(
            [
                ("recursive_list", recursive_list),
                ("recursive_dict", recursive_dict),
                ("mutual_recursion", mutual_recursion)
            ])
    @trace(
        "R-04",
        "C-02",
        "The copies of the recursive object should be hash-identical after pickling."
    )

    def test_recursive_stability(self, name, data):
        """
        Stability test for recursive data structures
        """
        data = data()

        data1 = self.sha256_pickle(data)
        data2 = self.sha256_pickle(data)

        FileWrite.write_file(self, "Stability", data, data1, data2)

        self.assertEqual(data1, data2)


    @parameterized.expand(dictionaries() + sets())
    @trace(
        "R-05",
        "COV-02",
        "The copies of the dict and set objects should be hash-identical after pickling."
    )    
    def test_sets_stability(self, name, data):
        """
        Tests the stability of dict and set objects by pickling two copies of the same object so as to see that their hash values are the same.
        """
        data1 = self.sha256_pickle(data)
        data2 = self.sha256_pickle(data)

        FileWrite.write_file(self, "Stability", data, data1, data2)

        self.assertEqual(data1, data2)

    def sha256_pickle(self, value: float, protocol: int | None = None) -> str:
        """
        A function that pickles the input value, and then returns its hash value.
        """
        if protocol is None:
            protocol = self.protocol
        data = pickle.dumps(value, protocol=protocol)
        return hashlib.sha256(data).hexdigest()


if __name__ == "__main__":
    unittest.main()
