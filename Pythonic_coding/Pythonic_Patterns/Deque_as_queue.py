"""
Problem: Use deque as queue (round-robin scheduler)

Given tasks as (name, time_needed) pairs and a time slice, run them
round-robin: the task at the front of the queue runs for up to
time_slice units; if it still needs more time, it goes to the back of
the queue. Return the task names in the order they finish.

Use collections.deque as the queue: list.pop(0) shifts every remaining
item each time, while deque.popleft() doesn't. Don't modify the input.

    round_robin([("A", 3), ("B", 1), ("C", 2)], time_slice=2) -> ["B", "C", "A"]

Write your logic in round_robin(), then run this file to see the results.
"""
import ast
import inspect
import textwrap
import unittest


def round_robin(tasks, time_slice):
    # TODO: write your logic here
    pass


class TestRoundRobin(unittest.TestCase):
    def test_example(self):
        self.assertEqual(round_robin([("A", 3), ("B", 1), ("C", 2)], 2), ["B", "C", "A"])

    def test_every_task_fits_in_one_slice(self):
        self.assertEqual(round_robin([("A", 1), ("B", 2)], 5), ["A", "B"])

    def test_slice_of_one(self):
        self.assertEqual(round_robin([("A", 2), ("B", 2), ("C", 1)], 1), ["C", "A", "B"])

    def test_no_tasks(self):
        self.assertEqual(round_robin([], 3), [])

    def test_does_not_modify_input(self):
        tasks = [("A", 3), ("B", 1)]
        round_robin(tasks, 2)
        self.assertEqual(tasks, [("A", 3), ("B", 1)])

    def test_uses_deque_as_queue(self):
        tree = ast.parse(textwrap.dedent(inspect.getsource(round_robin)))
        called = {
            getattr(node.func, "id", None) or getattr(node.func, "attr", None)
            for node in ast.walk(tree)
            if isinstance(node, ast.Call)
        }
        self.assertTrue(
            {"deque", "popleft"} <= called,
            "Use a collections.deque as the queue and take tasks with popleft()",
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
