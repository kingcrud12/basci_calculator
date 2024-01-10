import unittest
from utils import Calc

class TestCalc(unittest.TestCase):
    def setUp(self):
        self.c = Calc()

    def test_add(self):
        self.assertEqual(self.c.add(10, 5), 15)
        self.assertEqual(self.c.add(-1, 1), 0)

    def test_divide(self):
        self.assertEqual(self.c.divide(10, 2), 5)
        
        with self.assertRaises(ZeroDivisionError):
            self.c.divide(10, 0)

if __name__ == '__main__':
    unittest.main()