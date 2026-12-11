import unittest
from collections import defaultdict

from data_loader import *


class TestPickleResults(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        data = json_data("results_3.json")
        cls.grouped = group_by_type_and_id(data)


if __name__ == "__main__":
    unittest.main(verbosity=2)
