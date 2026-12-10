import math
import cmath
from fractions import Fraction
from pathlib import Path



def generate_objects():
    """Function to generate objects for the generate_hashes.py file"""

    z = complex(0, 2)
    z2 = complex(-0, 2)

    floats = {
        "standard": 0.1 + 0.2,
        "inf": float("inf"),
        "neg_inf": float("-inf"),
        "neg_zero": -0.0,
        "zero": 0.0,
        "nan": float("nan"),
        "pi": math.pi,
        "complex_zero": z.real,
        "neg_complex_zero": z2.real,
        "neg_fraction": Fraction(-5, 2),
        "fraction": Fraction(5, 2)
    }

    recursive_list = [2, 3, 1]

    recursive_list.append(recursive_list)

    recursive_dict = {"a": 1, "b": 2}

    recursive_dict["self"] = recursive_dict

    mutual_a = []

    mutual_b = [mutual_a]

    path = Path("start/dummy/path.txt")

    return {
        "floats": floats,
        "recursive_list": recursive_list,
        "recursive_dict": recursive_dict,
        "mutual_recursive": mutual_b,
        "path": path
    }
    
