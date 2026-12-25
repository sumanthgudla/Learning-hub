"""
Problem: Unzip paired records

Given (name, score) pairs, return two lists: all the names and all the
scores, each in the original order. Unzipping is zip() in reverse, and
the Python idiom for it is zip(*pairs).

  - With no pairs, return ([], []).
  - pairs may be a one-shot generator, so go through it only once.

    unzip_pairs([("Alice", 90), ("Bob", 85)]) -> (["Alice", "Bob"], [90, 85])

Write your logic in unzip_pairs(), then run this file to see the results.
"""
import ast
import inspect
import textwrap
import unittest


def unzip_pairs(pairs):
    # TODO: write your logic here
    pass


class TestUnzipPairs(unittest.TestCase):
    def test_basic_pairs(self):
        names, scores = unzip_pairs([("Alice", 90), ("Bob", 85), ("Cara", 77)])
        self.assertEqual(names, ["Alice", "Bob", "Cara"])
        self.assertEqual(scores, [90, 85, 77])

    def test_duplicate_names_are_kept(self):
        names, scores = unzip_pairs([("Alice", 90), ("Alice", 70)])
        self.assertEqual(names, ["Alice", "Alice"])
        self.assertEqual(scores, [90, 70])

    def test_empty_input(self):
        names, scores = unzip_pairs([])
        self.assertEqual(names, [])
        self.assertEqual(scores, [])

    def test_generator_input(self):
        pairs = ((name, len(name)) for name in ["Alice", "Bob"])
        names, scores = unzip_pairs(pairs)
        self.assertEqual(names, ["Alice", "Bob"])
        self.assertEqual(scores, [5, 3])

    def test_uses_zip_star(self):
        tree = ast.parse(textwrap.dedent(inspect.getsource(unzip_pairs)))
        self.assertTrue(
            any(
                isinstance(node, ast.Call)
                and isinstance(node.func, ast.Name)
                and node.func.id == "zip"
                and any(isinstance(arg, ast.Starred) for arg in node.args)
                for node in ast.walk(tree)
            ),
            "Unzip with zip(*pairs)",
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
