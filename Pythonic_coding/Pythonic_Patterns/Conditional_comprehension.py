"""
Problem: Conditional comprehension (clean sensor readings)

Given a list of sensor readings, return a new list where:
  - missing readings (None) are dropped
  - negative readings are replaced with 0
  - every other reading is kept as-is, in the same order

Use ONE list comprehension that both filters (drops items) and
transforms (if/else on each kept item).

    clean_readings([5, None, -3, 8, None, -1]) -> [5, 0, 8, 0]

Write your logic in clean_readings(), then run this file to see the results.
"""
import ast
import inspect
import textwrap
import unittest


def clean_readings(readings):
    # TODO: write your logic here
    new_list_reading=[num  if num > 0 else 0 for num in readings if num is not None ]
    return new_list_reading


class TestCleanReadings(unittest.TestCase):
    def test_mixed_values(self):
        self.assertEqual(clean_readings([5, None, -3, 8, None, -1]), [5, 0, 8, 0])

    def test_zero_is_kept(self):
        self.assertEqual(clean_readings([0, None, 0]), [0, 0])

    def test_all_none(self):
        self.assertEqual(clean_readings([None, None]), [])

    def test_empty_list(self):
        self.assertEqual(clean_readings([]), [])

    def test_does_not_modify_input(self):
        readings = [1, None, -1]
        clean_readings(readings)
        self.assertEqual(readings, [1, None, -1])

    def test_uses_conditional_comprehension(self):
        tree = ast.parse(textwrap.dedent(inspect.getsource(clean_readings)))
        self.assertTrue(
            any(
                isinstance(node, ast.ListComp)
                and any(isinstance(n, ast.IfExp) for n in ast.walk(node.elt))
                and any(gen.ifs for gen in node.generators)
                for node in ast.walk(tree)
            ),
            "Use one list comprehension with an if/else on each item AND an if that drops items",
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
