import unittest
from generate_test_objects import generate_objects
import pickle
import hashlib

class TestPickleStability(unittest.TestCase):
    """Class representing a test of pickle stability with different cases"""

    @classmethod
    def setUpClass(cls):
        cls.objects = generate_objects()
        cls.protocol = 4
    
    def test_floats(self):
        """Function to test pickle stability of float values"""

        floats = self.objects["floats"]

        data = pickle.dumps(floats, protocol=self.protocol)

        sha256_1 = hashlib.sha256(data).hexdigest()

        data = pickle.loads(data)

        data = pickle.dumps(data, protocol=self.protocol)

        sha256_2 = hashlib.sha256(data).hexdigest()

        self.assertEqual(sha256_1, sha256_2)


if __name__ == "__main__":
    unittest.main()
