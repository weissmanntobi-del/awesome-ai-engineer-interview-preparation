import unittest
from solution import call_with_retry, TransientError

class AssignmentTests(unittest.TestCase):
    def test_contract(self):
        from unittest.mock import Mock
        op = Mock(side_effect=[TransientError(), TransientError(), "ok"])
        delays = []
        self.assertEqual(call_with_retry(op, delays.append), "ok")
        self.assertEqual(delays, [0.1, 0.2])
        op = Mock(side_effect=ValueError())
        with self.assertRaises(ValueError): call_with_retry(op, delays.append)
        self.assertEqual(op.call_count, 1)
        op = Mock(side_effect=TransientError())
        with self.assertRaises(TransientError): call_with_retry(op, lambda _: None, 2)
        self.assertEqual(op.call_count, 2)

if __name__ == "__main__":
    unittest.main()
