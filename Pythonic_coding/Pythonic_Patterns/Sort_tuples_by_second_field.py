"""
Problem: Sort tuples by second field

Given (name, score) pairs, return a NEW list sorted by score (the second
field), lowest first. With descending=True, sort highest first.

  - Pairs with the same score keep their original order, in both directions.
  - Don't modify the input. pairs can be any iterable, e.g. dict.items().

    sort_by_second([("Alice", 90), ("Bob", 85), ("Cara", 95)])
        -> [("Bob", 85), ("Alice", 90), ("Cara", 95)]

Write your logic in sort_by_second(), then run this file to see the results.
"""
import ast
import inspect
import textwrap
import unittest


def sort_by_second(pairs, descending=False):
    newList=sorted(pairs,key=lambda x : x[1],reverse=descending)
    return newList


class TestSortBySecond(unittest.TestCase):
    def test_ascending(self):
        self.assertEqual(
            sort_by_second([("Alice", 90), ("Bob", 85), ("Cara", 95)]),
            [("Bob", 85), ("Alice", 90), ("Cara", 95)],
        )

    def test_descending(self):
        self.assertEqual(
            sort_by_second([("Alice", 90), ("Bob", 85), ("Cara", 95)], descending=True),
            [("Cara", 95), ("Alice", 90), ("Bob", 85)],
        )

    def test_ties_keep_original_order(self):
        self.assertEqual(
            sort_by_second([("Zed", 80), ("Amy", 80), ("Bob", 70)]),
            [("Bob", 70), ("Zed", 80), ("Amy", 80)],
        )

    def test_descending_ties_keep_original_order(self):
        self.assertEqual(
            sort_by_second([("Zed", 80), ("Amy", 80), ("Bob", 90)], descending=True),
            [("Bob", 90), ("Zed", 80), ("Amy", 80)],
        )

    def test_does_not_modify_input(self):
        pairs = [("Alice", 90), ("Bob", 85)]
        sort_by_second(pairs)
        self.assertEqual(pairs, [("Alice", 90), ("Bob", 85)])

    def test_dict_items(self):
        stock = {"apple": 3, "kiwi": 1, "fig": 2}
        self.assertEqual(sort_by_second(stock.items()), [("kiwi", 1), ("fig", 2), ("apple", 3)])

    def test_uses_key_function(self):
        tree = ast.parse(textwrap.dedent(inspect.getsource(sort_by_second)))
        self.assertTrue(
            any(
                isinstance(node, ast.Call) and any(kw.arg == "key" for kw in node.keywords)
                for node in ast.walk(tree)
            ),
            "Sort with a key function: sorted(..., key=...)",
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
