import unittest
from solution import ToolExecutor

class AssignmentTests(unittest.TestCase):
    def test_contract(self):
        from unittest.mock import Mock
        executor = ToolExecutor()
        tool = Mock(return_value="ok")
        self.assertEqual(executor.execute("a","k",{"x":1},tool), "ok")
        self.assertEqual(executor.execute("a","k",{"x":1},tool), "ok")
        self.assertEqual(tool.call_count, 1)
        with self.assertRaises(ValueError): executor.execute("a","k",{"x":2},tool)
        executor.execute("b","k",{"x":2},tool)
        self.assertEqual(tool.call_count, 2)
        failing = Mock(side_effect=[RuntimeError(), "ok"])
        with self.assertRaises(RuntimeError): executor.execute("a","new",{},failing)
        self.assertEqual(executor.execute("a","new",{},failing), "ok")

if __name__ == "__main__":
    unittest.main()
