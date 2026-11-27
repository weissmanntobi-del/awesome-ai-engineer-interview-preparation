import unittest
from solution import run_agent

class AssignmentTests(unittest.TestCase):
    def test_contract(self):
        self.assertEqual(run_agent("a", lambda _: None, 3), ("done", 1))
        self.assertEqual(run_agent("a", lambda s: s, 3), ("loop", 1))
        self.assertEqual(run_agent("a", lambda s: s + "a", 2), ("budget", 2))
        self.assertEqual(run_agent("a", lambda _: None, 0), ("budget", 0))

if __name__ == "__main__":
    unittest.main()
