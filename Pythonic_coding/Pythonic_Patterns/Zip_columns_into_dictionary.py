"""
Problem: Zip columns into dictionary (CSV rows -> records)

Given a header (list of column names) and rows (each row holds values in
the same column order), return a list with one dictionary per row that
maps each column name to its value. Pair names with values using zip().

zip() stops at the shorter input, so a row with missing or extra values
would silently lose data. Raise ValueError for such rows instead.
(Hint: zip() has a strict parameter.)

`rows` can be any iterable of rows, e.g. a csv.reader.

    rows_to_dicts(["id", "name"], [[1, "John"], [2, "Alice"]])
        -> [{"id": 1, "name": "John"}, {"id": 2, "name": "Alice"}]

Write your logic in rows_to_dicts(), then run this file to see the results.
"""
import ast
import csv
import inspect
import io
import textwrap
import unittest


def rows_to_dicts(header, rows):
    res=[]
    for row in rows:
        dictionary={}
        for hd,value in zip(header,row,strict=True):
            dictionary[hd]=value
        res.append(dictionary)
        
    return res


class TestRowsToDicts(unittest.TestCase):
    def test_basic_rows(self):
        header = ["id", "name", "dept"]
        rows = [[101, "John", "IT"], [102, "Alice", "HR"]]
        self.assertEqual(
            rows_to_dicts(header, rows),
            [
                {"id": 101, "name": "John", "dept": "IT"},
                {"id": 102, "name": "Alice", "dept": "HR"},
            ],
        )

    def test_no_rows(self):
        self.assertEqual(rows_to_dicts(["id", "name"], []), [])

    def test_row_with_missing_value_raises(self):
        with self.assertRaises(ValueError):
            rows_to_dicts(["id", "name", "dept"], [[101, "John", "IT"], [102, "Alice"]])

    def test_row_with_extra_value_raises(self):
        with self.assertRaises(ValueError):
            rows_to_dicts(["id", "name"], [[101, "John", "IT"]])

    def test_rows_from_csv_reader(self):
        reader = csv.reader(io.StringIO("id,name\n1,John\n2,Alice\n"))
        header = next(reader)
        self.assertEqual(
            rows_to_dicts(header, reader),
            [{"id": "1", "name": "John"}, {"id": "2", "name": "Alice"}],
        )

    def test_uses_zip(self):
        tree = ast.parse(textwrap.dedent(inspect.getsource(rows_to_dicts)))
        self.assertTrue(
            any(
                isinstance(node, ast.Call)
                and isinstance(node.func, ast.Name)
                and node.func.id == "zip"
                for node in ast.walk(tree)
            ),
            "Pair column names with values using zip()",
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
