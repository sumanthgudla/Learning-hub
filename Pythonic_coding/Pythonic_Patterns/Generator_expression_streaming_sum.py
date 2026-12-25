"""
Problem: Generator expression for streaming sum

Given an iterable of text lines, each holding one integer (like a huge
log file read line by line), return the total of all the numbers.
Skip blank lines.

The input may be a one-shot stream (a file or generator), so iterate it
only once, and use a generator expression inside sum() so no list is
ever built in memory.

    stream_total(["10\n", "\n", "-3\n", "5"]) -> 12

Write your logic in stream_total(), then run this file to see the results.
"""
import ast
import inspect
import io
import textwrap
import tracemalloc
import unittest


def stream_total(lines):
    nums=sum((int(num) for num in lines if num.strip()))
    return nums
    


class TestStreamTotal(unittest.TestCase):
    def test_list_of_lines(self):
        self.assertEqual(stream_total(["10\n", "20\n", "30\n"]), 60)

    def test_skips_blank_lines(self):
        self.assertEqual(stream_total(["10\n", "\n", "   \n", "5"]), 15)

    def test_negative_numbers(self):
        self.assertEqual(stream_total(["-3\n", "3\n", "-4\n"]), -4)

    def test_file_like_stream(self):
        self.assertEqual(stream_total(io.StringIO("1\n2\n\n3\n")), 6)

    def test_empty_stream(self):
        self.assertEqual(stream_total([]), 0)

    def test_memory_stays_flat(self):
        lines = (f"{i}\n" for i in range(100_000))
        tracemalloc.start()
        try:
            total = stream_total(lines)
            peak = tracemalloc.get_traced_memory()[1]
        finally:
            tracemalloc.stop()
        self.assertEqual(total, sum(range(100_000)))
        self.assertLess(peak, 1_000_000, "A list was built in memory - stream the values into sum()")

    def test_uses_generator_expression(self):
        tree = ast.parse(textwrap.dedent(inspect.getsource(stream_total)))
        self.assertTrue(
            any(isinstance(node, ast.GeneratorExp) for node in ast.walk(tree)),
            "Solve this with a generator expression: sum(... for ...)",
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
