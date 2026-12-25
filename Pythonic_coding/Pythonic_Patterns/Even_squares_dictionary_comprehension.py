"""
Problem: Even squares (dictionary comprehension)

Given a list of integers, return a dictionary mapping every EVEN number
to its square, using a dictionary comprehension.

    even_squares([1, 2, 3, 4]) -> {2: 4, 4: 16}

Write your logic in even_squares(), then run this file to see the results.
"""
import ast
import inspect
import textwrap
import unittest


def even_squares(numbers):
    squares={num:num*num for num in numbers if num%2==0}
    return squares


class TestEvenSquares(unittest.TestCase):
    def test_mixed_numbers(self):
        self.assertEqual(even_squares([1, 2, 3, 4, 5, 6]), {2: 4, 4: 16, 6: 36})

    def test_no_even_numbers(self):
        self.assertEqual(even_squares([1, 3, 5]), {})

    def test_empty_list(self):
        self.assertEqual(even_squares([]), {})

    def test_zero_and_negative_evens(self):
        self.assertEqual(even_squares([0, -2, -3]), {0: 0, -2: 4})

    def test_duplicates_collapse(self):
        self.assertEqual(even_squares([2, 2, 4]), {2: 4, 4: 16})

    def test_does_not_modify_input(self):
        numbers = [1, 2, 3, 4]
        even_squares(numbers)
        self.assertEqual(numbers, [1, 2, 3, 4])

    def test_uses_dict_comprehension(self):
        tree = ast.parse(textwrap.dedent(inspect.getsource(even_squares)))
        self.assertTrue(
            any(isinstance(node, ast.DictComp) for node in ast.walk(tree)),
            "Solve this with a dictionary comprehension",
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
