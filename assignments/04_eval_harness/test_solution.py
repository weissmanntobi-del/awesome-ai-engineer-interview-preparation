import unittest
from solution import evaluate

class AssignmentTests(unittest.TestCase):
    def test_contract(self):
        self.assertEqual(evaluate([("Yes", " yes ", {"a","b"}, {"a"}), ("no","yes",{"c"},{"c"})]), {"exact_match": 0.5, "recall": 0.75})
        with self.assertRaises(ValueError): evaluate([])
        with self.assertRaises(ValueError): evaluate([("a","a",set(),set())])

if __name__ == "__main__":
    unittest.main()
