"""
Problem: Use itertools.chain to flatten one level

An API returns results in pages: an iterable of lists. Return an
iterator over all the items, page by page, flattening ONE level only
(a list inside a page stays a list).

Stay lazy: pages may be fetched on demand, so don't pull a page until
its items are needed. itertools.chain has a constructor made for an
iterable of iterables.

    list(flatten_pages([[1, 2], [3], [], [4, [5, 6]]])) -> [1, 2, 3, 4, [5, 6]]

Write your logic in flatten_pages(), then run this file to see the results.
"""
import ast
import inspect
import textwrap
import unittest


def flatten_pages(pages):
    # TODO: write your logic here
    pass


class TestFlattenPages(unittest.TestCase):
    def test_flattens_one_level(self):
        self.assertEqual(list(flatten_pages([[1, 2], [3], [], [4, [5, 6]]])), [1, 2, 3, 4, [5, 6]])

    def test_no_items(self):
        self.assertEqual(list(flatten_pages([])), [])
        self.assertEqual(list(flatten_pages([[], []])), [])

    def test_pulls_pages_lazily(self):
        fetched = []

        def pages():
            for page in ([1, 2], [3, 4], [5, 6]):
                fetched.append(page)
                yield page

        items = iter(flatten_pages(pages()))
        self.assertEqual([next(items), next(items)], [1, 2])
        self.assertEqual(len(fetched), 1, "Only the first page should be fetched so far")

    def test_uses_itertools_chain(self):
        tree = ast.parse(textwrap.dedent(inspect.getsource(flatten_pages)))
        called = {
            getattr(node.func, "id", None) or getattr(node.func, "attr", None)
            for node in ast.walk(tree)
            if isinstance(node, ast.Call)
        }
        self.assertTrue(called & {"chain", "from_iterable"}, "Flatten with itertools.chain")


if __name__ == "__main__":
    unittest.main(verbosity=2)
