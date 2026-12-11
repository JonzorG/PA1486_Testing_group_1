from utils.trace import trace
import unittest
import hashlib
import json
import pickle
import math
from pathlib import Path

class TestPICase(unittest.TestCase):

    """
    A test case for the mathematical value PI to check if it is table under pickle
    """

    def setUp(self):

        """
        A setup function that gets called internally within the unittest.TestCase construct so that values are available in the test function.
        """

        self.obj = math.pi
        self.protocol = 4

    



    @trace("test","test")
    def test_floating_point_stability(self):

        """
        Function that runs the stability test on pickle
        """

        data1 = pickle.dumps(obj=self.obj, protocol=self.protocol)

        data2 = pickle.dumps(obj=self.obj, protocol=self.protocol)


        pi_sha256_1 = hashlib.sha256(data1).hexdigest()

        pi_sha256_2 = hashlib.sha256(data2).hexdigest()

        self.assertEqual(pi_sha256_1, pi_sha256_2)

        # Fix this later with different operative systems and python versions so it gets added to the results.json file

        dict = {}

        if Path("results.json").exists():
            with open("results.json", "w") as file:
                json.dump(dict, file)

        else:
            with open("results.json", "w") as file:
                json.dump(dict, file)


if __name__ == "__main__":
    unittest.main()
    
