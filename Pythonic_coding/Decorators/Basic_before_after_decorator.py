"""
Problem: Basic before-after decorator

Write a decorator `before_after` that prints a line before and after
the decorated function runs, using the function's name:

    @before_after
    def greet(name):
        print(f"Hello, {name}")

    greet("Sam") prints:
        Before greet
        Hello, Sam
        After greet

  - The messages belong to each CALL: nothing should print when the
    decorator is applied (the @ line), and every call prints them again.
  - Pass the call's arguments through to the function.

Write your logic in before_after(), then run this file to see the results.
"""
import contextlib
import io
import unittest


def before_after(func):
    def wrapper(*args,**kwargs):
        print(f"Before {func.__name__}")
        res=func(*args,**kwargs)
        print(f"After {func.__name__}")
        return res
    return wrapper


class TestBeforeAfter(unittest.TestCase):
    def printed_lines(self, func, *args):
        buffer = io.StringIO()
        with contextlib.redirect_stdout(buffer):
            func(*args)
        return buffer.getvalue().splitlines()

    def test_messages_wrap_the_call(self):
        @before_after
        def greet(name):
            print(f"Hello, {name}")

        self.assertEqual(self.printed_lines(greet, "Sam"), ["Before greet", "Hello, Sam", "After greet"])

    def test_uses_the_decorated_function_name(self):
        @before_after
        def add_item():
            print("adding")

        self.assertEqual(self.printed_lines(add_item), ["Before add_item", "adding", "After add_item"])

    def test_prints_on_every_call(self):
        @before_after
        def ping():
            print("ping")

        def call_twice():
            ping()
            ping()

        self.assertEqual(self.printed_lines(call_twice), ["Before ping", "ping", "After ping"] * 2)

    def test_decorating_prints_nothing(self):
        def quiet():
            print("quiet")

        self.assertEqual(self.printed_lines(before_after, quiet), [])


if __name__ == "__main__":
    unittest.main(verbosity=2)
