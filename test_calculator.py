import unittest
from calculator import add, subtract, multiply, divide, exponent, percentage, calculate

class TestCalculator(unittest.TestCase):

    def test_add(self):
        self.assertEqual(add(10, 5), 15)
        self.assertEqual(add(-1, 1), 0)
        self.assertEqual(add(-1, -1), -2)

    def test_subtract(self):
        self.assertEqual(subtract(10, 5), 5)
        self.assertEqual(subtract(-1, 1), -2)
        self.assertEqual(subtract(-1, -1), 0)

    def test_multiply(self):
        self.assertEqual(multiply(10, 5), 50)
        self.assertEqual(multiply(-1, 1), -1)
        self.assertEqual(multiply(-1, -1), 1)

    def test_divide(self):
        self.assertEqual(divide(10, 5), 2)
        self.assertEqual(divide(-1, 1), -1)
        self.assertEqual(divide(-1, -1), 1)
        self.assertEqual(divide(5, 2), 2.5)
        with self.assertRaises(ValueError):
            divide(10, 0)

    def test_exponent(self):
        self.assertEqual(exponent(2, 3), 8)
        self.assertEqual(exponent(5, 2), 25)
        self.assertEqual(exponent(10, 0), 1)

    def test_percentage(self):
        self.assertEqual(percentage(50, 100), 50)
        self.assertEqual(percentage(25, 200), 50)
        self.assertEqual(percentage(10, 50), 5)

    def test_calculate_add(self):
        self.assertEqual(calculate(10, '+', 5), 15)

    def test_calculate_subtract(self):
        self.assertEqual(calculate(10, '-', 5), 5)

    def test_calculate_multiply(self):
        self.assertEqual(calculate(10, '*', 5), 50)

    def test_calculate_divide(self):
        self.assertEqual(calculate(10, '/', 5), 2)
        self.assertEqual(calculate(5, '/', 2), 2.5)

    def test_calculate_exponent(self):
        self.assertEqual(calculate(2, '**', 3), 8)

    def test_calculate_percentage(self):
        self.assertEqual(calculate(50, '%', 100), 50)

    def test_calculate_divide_by_zero(self):
        with self.assertRaises(ValueError):
            calculate(10, '/', 0)

    def test_calculate_unknown_operator(self):
        with self.assertRaises(ValueError):
            calculate(10, '^', 5)

if __name__ == '__main__':
    unittest.main()
