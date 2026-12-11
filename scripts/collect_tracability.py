""" This is going to the file that runs last, this should gather the data from the diffrent python version runs and os runs. It should collect that data from the results.json file. This should run last in CI jobs"""
from dataclasses import dataclass
import unittest


REQUIREMENTS = {


        "F-01": {
            "function": "floats",
            "priority": "",
            "expected": "floats",

            }



        }



@dataclass
class TestInfo:
    meta:str
    id : str
    desc : str


def collect_traced_tests(start_dir = "tests"):

    suite = unittest.defaultTestLoader.discover(start_dir)

    def walk(test_items):
        if(isinstance(test_items,unittest.TestSuite)):
            for sub in test_items:
                yield from walk(sub)
        else:
            method = getattr(test_items,test_items._testMethodName)
            doc_string = method.__doc__
            meta = getattr(method,"_trace",None)
            if meta:
                yield TestInfo(meta=meta, id=test_items.id(), desc=doc_string)

    return list(walk(suite))

if __name__ == "__main__" :
   name = collect_traced_tests()
   print(name)







