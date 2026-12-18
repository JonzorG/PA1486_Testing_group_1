import hashlib
import math
import pickle
import unittest

from parameterized import parameterized
from utils.datastructures import (
    dictionaries,
    sets,
)
from utils.recursive_data import (
    mutual_recursion,
    recursive_dict,
    recursive_list,
)
from utils.test_gather import FileWrite
from utils.trace import trace


class TestStabilityCase(unittest.TestCase):
    """
    A test case for the mathematical value PI to check if it is table under pickle
    """

    def setUp(self):
        """
        A setup method that gets called internally within the unittest.TestCase construct so that values are available in the test Method.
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
            ("float", -math.e),
            ("float", 3.14159265358979323)
        ]
    )

    @trace(
        "R-04",
        "CS-01", 
        "Copies of a float object should be hash-identical after pickling and hashing both of them."
    )
    def test_float_stability(self, name, data):
        """
        Method that checks the stability of pickle on float objects.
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
        "CS-02",
        "Copies of a recursive object should be hash-identical after pickling and hashing them both."
    )

    def test_recursive_stability(self, name, data):
        """
        Method that checks the stability of pickle on recursive data structures.
        """
        data = data()

        data1 = self.sha256_pickle(data)
        data2 = self.sha256_pickle(data)

        FileWrite.write_file(self, "Stability", data, data1, data2)

        self.assertEqual(data1, data2)


    @parameterized.expand(dictionaries() + sets())
    @trace(
        "R-04",
        "CS-03",
        "Copies of dict and set objects should be hash-identical after pickling and hashing them both."
    )    
    def test_sets_stability(self, name, data):
        """
        Method that checks the stability of pickle on set and dictionary objects.
        """
        data1 = self.sha256_pickle(data)
        data2 = self.sha256_pickle(data)

        FileWrite.write_file(self, "Stability", data, data1, data2)

        self.assertEqual(data1, data2)

    def sha256_pickle(self, value: float, protocol: int | None = None) -> str:
        """
        A method that pickles the input value, and then returns its hash value.
        """
        if protocol is None:
            protocol = self.protocol
        data = pickle.dumps(value, protocol=protocol)
        return hashlib.sha256(data).hexdigest()


    @parameterized.expand(
        [
            ("string", "Hello World"),
            ("string", "!%&/()=?"),
            ("string", "中文测试"),
            ("string",""),
            ("string", ''),
            ("string","مرحبا بالعالم"),
            ("string", "שלום עולם")
        ]
    )
    @trace(
            "R-04",
            "CS-04",
            "The pickled hashed strings should be hash-identical to eachother."
        )
    def test_string_stability(self, name, data):
            """
            Method that checks the stability of pickle on string objects.
            """
            data1 = self.sha256_pickle(data)
            data2 = self.sha256_pickle(data)
    
            FileWrite.write_file(self, "Stability", data, data1, data2)
    
            self.assertEqual(data1, data2)

if __name__ == "__main__":
    unittest.main()
