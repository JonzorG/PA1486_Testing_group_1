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
            ("float", -math.e),
            ("float", 3.14159265358979323)
        ]
    )
    @trace(
        "R-03",
        "CC-01",
        "The unpickled hashed float object should be hash-identical to the originally hashed float object."
    )
    def test_float_correctness(self, name, data):
        """
        Method that checks the correctness of pickle on float objects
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
        "R-03",
        "CC-02",
        "The unpickled hashed recursive object should be hash-identical to the originally hashed float object."
    )
    def test_recursive_correctness(self, name, data):
        """
        Method that checks the correctness of pickle on recursive data structures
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
        "R-03",
        "CC-03",
        "The unpickled hashed dict and set objects should be hash-identical to the originally hashed float object."
    )
    def test_sets_correctness(self, name, data):
        """
        Method that checks the correctness of pickle on set and dictionary objects.
        """
        data1 = self.sha256_pickle(data)
        data2 = pickle.dumps(data, protocol=self.protocol)
        data2 = pickle.loads(data2)
        data2 = self.sha256_pickle(data2)
        
        FileWrite.write_file(self, "Correctness", data, data1, data2)

        self.assertEqual(data1, data2)

        

    def sha256_pickle(self, value: float, protocol: int | None = None) -> str:
        """
        A Method to return the sha256 of the input value.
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
        "R-03",
        "CC-04",
        "The pickled hashed strings should be hash-identical to eachother."
    )
    
    def test_string_correctness(self, name, data):
            """
            Method that checks the correctness of pickle on different types of string objects, such as empty strings, 
            special characters, different alphabets etc.
            """
    
            data1 = self.sha256_pickle(data)
    
            data2 = pickle.dumps(data, protocol=self.protocol)
            data2 = pickle.loads(data2)
            data2 = self.sha256_pickle(data2)
    
            FileWrite.write_file(self, "Correctness", data, data1, data2)
            self.assertEqual(data1, data2)
    

if __name__ == "__main__":
    unittest.main()
