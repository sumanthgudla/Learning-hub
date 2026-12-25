"""
Problem: Use defaultdict to group records (two levels)

Given employee records (dicts with "name", "dept" and "role"), group the
names by department, then by role:

    {"IT": {"dev": ["John", "Bob"], "qa": ["Eve"]}, "HR": {"recruiter": ["Alice"]}}

  - Names stay in their original order inside each group.
  - Build the groups with defaultdict. You'll need one inside another.
  - Return plain dicts at both levels, so looking up a department or role
    that doesn't exist raises KeyError instead of quietly giving back an
    empty group.

Write your logic in group_by_dept_and_role(), then run this file to see the results.
"""
import ast
import inspect
import textwrap
import unittest


def group_by_dept_and_role(employees):
    # TODO: write your logic here
    pass


class TestGroupByDeptAndRole(unittest.TestCase):
    EMPLOYEES = [
        {"name": "John", "dept": "IT", "role": "dev"},
        {"name": "Alice", "dept": "HR", "role": "recruiter"},
        {"name": "Bob", "dept": "IT", "role": "dev"},
        {"name": "Eve", "dept": "IT", "role": "qa"},
        {"name": "Dan", "dept": "HR", "role": "recruiter"},
    ]

    def test_groups_by_dept_then_role(self):
        self.assertEqual(
            group_by_dept_and_role(self.EMPLOYEES),
            {
                "IT": {"dev": ["John", "Bob"], "qa": ["Eve"]},
                "HR": {"recruiter": ["Alice", "Dan"]},
            },
        )

    def test_empty_input(self):
        self.assertEqual(group_by_dept_and_role([]), {})

    def test_unknown_dept_raises_key_error(self):
        groups = group_by_dept_and_role(self.EMPLOYEES)
        with self.assertRaises(KeyError):
            _ = groups["Sales"]

    def test_unknown_role_raises_key_error(self):
        groups = group_by_dept_and_role(self.EMPLOYEES)
        with self.assertRaises(KeyError):
            _ = groups["IT"]["manager"]

    def test_uses_defaultdict(self):
        tree = ast.parse(textwrap.dedent(inspect.getsource(group_by_dept_and_role)))
        called = {
            getattr(node.func, "id", None) or getattr(node.func, "attr", None)
            for node in ast.walk(tree)
            if isinstance(node, ast.Call)
        }
        self.assertIn("defaultdict", called, "Build the groups with collections.defaultdict")


if __name__ == "__main__":
    unittest.main(verbosity=2)
