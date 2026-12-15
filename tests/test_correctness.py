import hashlib
import math
import pickle
import unittest
from utils.test_gather import FileWrite
from parameterized import parameterized, parameterized_class
from utils.recursive_data import (
    recursive_list,
    recursive_dict,
    mutual_recursion,
)
from utils.datastructures import (
    sets,
    dictionaries,
)
from utils.trace import trace

class TestCorrectnessCase(unittest.TestCase):

    def setUp(self):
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
        "CF-01",
        "The unpickled hashed float object should be hash-identical to the originally hashed float object."
    )
    def test_float_correctness(self, name, data):
        """
        Tests that float objects are pickled and unpickled correctly by comparing the objects' hash to it's originally hashed version.
        """

        data1 = self.sha256_pickle(data)

        data2 = pickle.dumps(data, protocol=self.protocol)
        data2 = pickle.loads(data2)
        data2 = self.sha256_pickle(data2)

        FileWrite.write_file(self, "Correctness", data, data1, data2)
        self.assertEqual(data1, data2)



    @parameterized.expand(
            [
                ("recursive_list", recursive_list),
                ("recursive_dict", recursive_dict),
                ("mutual_recursion", mutual_recursion)
            ])
    @trace(
        "R-04",
        "CR-01",
        "The unpickled hashed recursive object should be hash-identical to the originally hashed float object."
    )
    def test_recursive_correctness(self, name, data):
        """
        Tests that recursive objects such as lists and dicts are correctly unpickled by comparing the hashed unpickled object to it's originally hashed object.
        """

        data = data()

        data1 = self.sha256_pickle(data)
        data2 = pickle.dumps(data, protocol=self.protocol)
        data2 = pickle.loads(data2)
        data2 = self.sha256_pickle(data2)

        FileWrite.write_file(self, "Correctness", data, data1, data2)

        self.assertEqual(data1, data2)

    @parameterized.expand(dictionaries() + sets())
    @trace(
        "R-05",
        "COV-01",
        "The unpickled hashed dict and set objects should be hash-identical to the originally hashed float object."
    )
    def test_sets_correctness(self, name, data):
        """
        Tests that dict and set objects are correctly unpickled by comparing the hashed unpickled object to it's originally hashed object.
        """
        data1 = self.sha256_pickle(data)
        data2 = pickle.dumps(data, protocol=self.protocol)
        data2 = pickle.loads(data2)
        data2 = self.sha256_pickle(data2)
        
        FileWrite.write_file(self, "Correctness", data, data1, data2)

        self.assertEqual(data1, data2)

        

    def sha256_pickle(self, value: float, protocol: int | None = None) -> str:
        """
        A function to return the sha256 of the input value.
        """
        if protocol is None:
            protocol = self.protocol
        data = pickle.dumps(value, protocol=protocol)
        return hashlib.sha256(data).hexdigest()
    
if __name__ == "__main__":
    unittest.main()
