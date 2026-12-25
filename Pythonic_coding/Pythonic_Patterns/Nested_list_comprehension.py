"""
Problem: Nested list comprehension (transpose a matrix)

Given a matrix as a list of rows, return its transpose: row i of the
result is column i of the input. Build it with a nested list
comprehension, i.e. a list comprehension inside another one.

    transpose([[1, 2, 3],
               [4, 5, 6]])  ->  [[1, 4], [2, 5], [3, 6]]

Write your logic in transpose(), then run this file to see the results.
"""
import ast
import inspect
import textwrap
import unittest


def transpose(matrix):
    res=[matrix[cidx][ridx] for ridx,row in enumerate(matrix) for cidx,col in enumerate(row)]
            
            
    # TODO: write your logic here


class TestTranspose(unittest.TestCase):
    def test_square_matrix(self):
        self.assertEqual(
            transpose([[1, 2, 3], [4, 5, 6], [7, 8, 9]]),
            [[1, 4, 7], [2, 5, 8], [3, 6, 9]],
        )

    def test_rectangular_matrix(self):
        self.assertEqual(transpose([[1, 2, 3], [4, 5, 6]]), [[1, 4], [2, 5], [3, 6]])

    def test_single_row(self):
        self.assertEqual(transpose([[1, 2, 3]]), [[1], [2], [3]])

    def test_single_column(self):
        self.assertEqual(transpose([[1], [2], [3]]), [[1, 2, 3]])

    def test_empty_matrix(self):
        self.assertEqual(transpose([]), [])

    def test_does_not_modify_input(self):
        matrix = [[1, 2], [3, 4]]
        transpose(matrix)
        self.assertEqual(matrix, [[1, 2], [3, 4]])

    def test_uses_nested_list_comprehension(self):
        tree = ast.parse(textwrap.dedent(inspect.getsource(transpose)))
        nested = any(
            isinstance(node, ast.ListComp)
            and any(isinstance(inner, ast.ListComp) for inner in ast.walk(node.elt))
            for node in ast.walk(tree)
        )
        self.assertTrue(nested, "Solve this with a nested list comprehension: [[... for ...] for ...]")


if __name__ == "__main__":
    unittest.main(verbosity=2)
