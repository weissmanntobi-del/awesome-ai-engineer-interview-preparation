import unittest
from solution import retrieve

class AssignmentTests(unittest.TestCase):
    def test_contract(self):
        docs = [("b","x","AI search"),("a","x","AI search"),("z","y","AI search"),("c","x","AI")]
        self.assertEqual(retrieve("AI search", docs, "x"), ["a","b","c"])
        self.assertEqual(retrieve("missing", docs, "x"), [])
        self.assertEqual(retrieve("AI", docs, "x", 0), [])
        with self.assertRaises(ValueError): retrieve("AI", docs, "x", -1)

if __name__ == "__main__":
    unittest.main()
