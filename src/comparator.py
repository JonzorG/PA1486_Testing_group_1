import unittest
from generate_test_objects import generate_objects

class TestPickleStability(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.objects = generate_objects()
    
    def test_floating_point(self):

        floats = self.objects["floats"]

        inf = floats[""]
