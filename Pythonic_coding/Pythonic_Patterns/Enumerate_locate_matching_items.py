"""
Problem: Use enumerate to locate matching items (mini grep)

Given lines of text and a keyword, return a list of (line_number, line)
tuples for every line that contains the keyword, ignoring case.
Line numbers start at 1, like in an editor, and each line is returned
exactly as it was given.

`lines` can be any iterable of strings - a list or a one-shot generator -
so use enumerate() instead of range(len(...)) or .index().

    find_matches(["INFO start", "ERROR disk full", "info done", "error retry"], "error")
        -> [(2, "ERROR disk full"), (4, "error retry")]

Write your logic in find_matches(), then run this file to see the results.
"""
import ast
import inspect
import textwrap
import unittest


def find_matches(lines, keyword):
    res=[]
    for idx,line in enumerate(lines):
        if keyword.lower() in line.lower():
            res.append((idx+1,line))
    return res
            
        
   


class TestFindMatches(unittest.TestCase):
    def test_basic_matches(self):
        lines = ["INFO start", "ERROR disk full", "info done", "error retry"]
        self.assertEqual(
            find_matches(lines, "error"),
            [(2, "ERROR disk full"), (4, "error retry")],
        )

    def test_keyword_case_is_ignored(self):
        self.assertEqual(find_matches(["Timeout", "ok"], "TIMEOUT"), [(1, "Timeout")])

    def test_duplicate_lines_keep_their_own_numbers(self):
        self.assertEqual(find_matches(["ok", "fail", "fail"], "fail"), [(2, "fail"), (3, "fail")])

    def test_no_matches(self):
        self.assertEqual(find_matches(["a", "b"], "z"), [])

    def test_empty_input(self):
        self.assertEqual(find_matches([], "error"), [])

    def test_generator_input(self):
        lines = (line for line in ["start", "ERROR x", "end"])
        self.assertEqual(find_matches(lines, "error"), [(2, "ERROR x")])

    def test_uses_enumerate(self):
        tree = ast.parse(textwrap.dedent(inspect.getsource(find_matches)))
        self.assertTrue(
            any(
                isinstance(node, ast.Call)
                and isinstance(node.func, ast.Name)
                and node.func.id == "enumerate"
                for node in ast.walk(tree)
            ),
            "Solve this with enumerate() instead of a manual counter",
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
