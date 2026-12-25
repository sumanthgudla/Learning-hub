"""
Problem: Decorator preserves return value

Write a decorator `log_result` that prints what the decorated function
returned, then hands that result back to the caller unchanged:

    @log_result
    def add(a, b):
        return a + b

    total = add(2, 3)    # prints: add returned 5
    total                # -> 5

  - Each call prints exactly one line, showing the result with repr()
    so strings keep their quotes:  greet returned 'hi'
  - Return the result exactly as the function gave it - the very same
    object, even when it's falsy (0, "", [], False, None).
  - Run the decorated function exactly ONCE per call.
  - Pass positional and keyword arguments through.

Write your logic in log_result(), then run this file to see the results.
"""
import contextlib
import io
import unittest


def log_result(func):
    # TODO: write your logic here
    pass


class TestLogResult(unittest.TestCase):
    def call(self, func, *args, **kwargs):
        """Call func while capturing what it prints. Returns (result, printed lines)."""
        buffer = io.StringIO()
        with contextlib.redirect_stdout(buffer):
            result = func(*args, **kwargs)
        return result, buffer.getvalue().splitlines()

    def test_returns_the_result(self):
        @log_result
        def add(a, b):
            return a + b

        result, _ = self.call(add, 2, 3)
        self.assertEqual(result, 5)

    def test_logs_the_result_with_repr(self):
        @log_result
        def greet():
            return "hi"

        _, lines = self.call(greet)
        self.assertEqual(lines, ["greet returned 'hi'"])

    def test_falsy_results_come_back_unchanged(self):
        @log_result
        def echo(value):
            return value

        for value in (0, "", [], False, None):
            with self.subTest(value=value):
                result, lines = self.call(echo, value)
                self.assertIs(result, value)
                self.assertEqual(lines, [f"echo returned {value!r}"])

    def test_runs_the_function_once_per_call(self):
        calls = []

        @log_result
        def record():
            calls.append("called")
            return len(calls)

        result, _ = self.call(record)
        self.assertEqual(result, 1)
        self.assertEqual(calls, ["called"])

    def test_passes_args_and_kwargs(self):
        @log_result
        def power(base, exponent=2):
            return base ** exponent

        result, lines = self.call(power, 2, exponent=10)
        self.assertEqual(result, 1024)
        self.assertEqual(lines, ["power returned 1024"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
