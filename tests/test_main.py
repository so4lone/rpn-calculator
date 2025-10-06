import unittest
from src.main import calculate, tokenize, infix_to_rpn, evaluate_rpn


class TestCalculator(unittest.TestCase):

    def test_tokenize_simple(self):
        self.assertEqual(tokenize("3+4"), ['3', '+', '4'])
        self.assertEqual(tokenize("10 - 2"), ['10', '-', '2'])

    def test_tokenize_unary_minus(self):
        self.assertEqual(tokenize("-5"), ['~', '5'])
        self.assertEqual(tokenize("(-3)"), ['(', '~', '3', ')'])
        self.assertEqual(tokenize("2 * -3"), ['2', '*', '~', '3'])

    def test_infix_to_rpn(self):
        self.assertEqual(infix_to_rpn(['3', '+', '4']), ['3', '4', '+'])
        self.assertEqual(
            infix_to_rpn(['2', '+', '3', '*', '4']),
            ['2', '3', '4', '*', '+']
        )
        self.assertEqual(
            infix_to_rpn(['(', '3', '+', '4', ')', '*', '2']),
            ['3', '4', '+', '2', '*']
        )

    def test_evaluate_rpn(self):
        self.assertEqual(evaluate_rpn(['3', '4', '+']), 7.0)
        self.assertEqual(evaluate_rpn(['2', '3', '4', '*', '+']), 14.0)
        self.assertEqual(evaluate_rpn(['15', '3', '/']), 5.0)

    def test_calculate_basic(self):
        self.assertEqual(calculate("3 + 4"), 7.0)
        self.assertEqual(calculate("2 * (3 + 4)"), 14.0)
        self.assertEqual(calculate("10 - 2 * 3"), 4.0)

    def test_calculate_unary(self):
        self.assertEqual(calculate("-5 + 3"), -2.0)
        self.assertEqual(calculate("2 * -3"), -6.0)

    def test_calculate_division(self):
        self.assertEqual(calculate("8 / 2"), 4.0)
        with self.assertRaises(ZeroDivisionError):
            calculate("5 / 0")

    def test_calculate_invalid(self):
        with self.assertRaises(ValueError):
            calculate("3 + ")
        with self.assertRaises(ValueError):
            calculate("(3 + 4")


if __name__ == '__main__':
    unittest.main()
