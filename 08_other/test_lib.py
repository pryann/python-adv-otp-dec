import unittest
from lib import summa, divide


class TestMathFunctions(unittest.TestCase):
    def test_summa(self):
        self.assertEqual(summa(5, 3), 8)
        self.assertEqual(summa(-5, 5), 0)
        self.assertEqual(summa(0, 0), 0)

    def test_divide(self):
        self.assertEqual(divide(10, 2), 4)
        self.assertAlmostEqual(divide(7, 3), 2.3333333)
        self.assertRaises(ValueError, divide, 5, 0)


if __name__ == "__main__":
    unittest.main()
