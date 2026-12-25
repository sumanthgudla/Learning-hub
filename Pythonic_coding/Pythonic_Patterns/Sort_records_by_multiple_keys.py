"""
Problem: Sort records by multiple keys

Given order records (dicts with "customer", "date" and "amount"), return
a NEW list of the same records sorted by:
  1. customer, A to Z
  2. date, newest first (dates are "YYYY-MM-DD" strings)
  3. amount, largest first

A minus sign won't work on a date string, so think about how to get
newest first. Don't modify the input.

    sort_orders([
        {"customer": "bob", "date": "2026-01-05", "amount": 20},
        {"customer": "alice", "date": "2026-01-01", "amount": 50},
        {"customer": "alice", "date": "2026-03-10", "amount": 10},
    ])
    -> the same three dicts, in this order:
       alice 2026-03-10, alice 2026-01-01, bob 2026-01-05

Write your logic in sort_orders(), then run this file to see the results.
"""
import ast
import inspect
import textwrap
import unittest


def sort_orders(orders):
    sorted_orders=sorted(orders.items(),key=lambda x : (x[0],x[1],-x[2]))
    return sorted_orders



class TestSortOrders(unittest.TestCase):
    def test_customer_a_to_z(self):
        orders = [
            {"customer": "bob", "date": "2026-01-02", "amount": 10},
            {"customer": "carol", "date": "2026-01-03", "amount": 10},
            {"customer": "alice", "date": "2026-01-01", "amount": 10},
        ]
        self.assertEqual([o["customer"] for o in sort_orders(orders)], ["alice", "bob", "carol"])

    def test_newest_date_first_for_same_customer(self):
        orders = [
            {"customer": "alice", "date": "2026-01-01", "amount": 10},
            {"customer": "alice", "date": "2026-03-10", "amount": 10},
            {"customer": "alice", "date": "2025-12-31", "amount": 10},
        ]
        self.assertEqual(
            [o["date"] for o in sort_orders(orders)],
            ["2026-03-10", "2026-01-01", "2025-12-31"],
        )

    def test_largest_amount_first_for_same_customer_and_date(self):
        orders = [
            {"customer": "alice", "date": "2026-03-10", "amount": 10},
            {"customer": "alice", "date": "2026-03-10", "amount": 40},
            {"customer": "alice", "date": "2026-03-10", "amount": 25},
        ]
        self.assertEqual([o["amount"] for o in sort_orders(orders)], [40, 25, 10])

    def test_all_keys_together(self):
        orders = [
            {"customer": "bob", "date": "2026-01-05", "amount": 20},
            {"customer": "alice", "date": "2026-01-01", "amount": 50},
            {"customer": "alice", "date": "2026-03-10", "amount": 10},
            {"customer": "carol", "date": "2026-02-01", "amount": 5},
            {"customer": "alice", "date": "2026-03-10", "amount": 40},
            {"customer": "bob", "date": "2026-02-14", "amount": 15},
        ]
        self.assertEqual(
            [(o["customer"], o["date"], o["amount"]) for o in sort_orders(orders)],
            [
                ("alice", "2026-03-10", 40),
                ("alice", "2026-03-10", 10),
                ("alice", "2026-01-01", 50),
                ("bob", "2026-02-14", 15),
                ("bob", "2026-01-05", 20),
                ("carol", "2026-02-01", 5),
            ],
        )

    def test_does_not_modify_input(self):
        orders = [
            {"customer": "bob", "date": "2026-01-05", "amount": 20},
            {"customer": "alice", "date": "2026-01-01", "amount": 50},
        ]
        sort_orders(orders)
        self.assertEqual([o["customer"] for o in orders], ["bob", "alice"])

    def test_uses_key_function(self):
        tree = ast.parse(textwrap.dedent(inspect.getsource(sort_orders)))
        self.assertTrue(
            any(
                isinstance(node, ast.Call) and any(kw.arg == "key" for kw in node.keywords)
                for node in ast.walk(tree)
            ),
            "Sort with a key function: sorted(..., key=...)",
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
