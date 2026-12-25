"""
Problem: Set comprehension (unique email domains)

Given a list of email addresses, return the SET of unique domains
(the part after "@"), in lowercase so "Gmail.com" and "gmail.com"
count as one. Skip entries that have no "@".

    unique_domains(["alice@gmail.com", "bob@Yahoo.com", "carol@GMAIL.com"])
        -> {"gmail.com", "yahoo.com"}

Write your logic in unique_domains(), then run this file to see the results.
"""
import ast
import inspect
import textwrap
import unittest


def unique_domains(emails):
    # TODO: write your logic here
    unique_emails = {email.split('@')[1].lower() for email in emails if '@' in email}
    print("Unique emails",unique_emails)
    return unique_emails
    


class TestUniqueDomains(unittest.TestCase):
    def test_duplicates_collapse(self):
        self.assertEqual(
            unique_domains(["alice@gmail.com", "bob@yahoo.com", "carol@gmail.com"]),
            {"gmail.com", "yahoo.com"},
        )

    def test_case_insensitive(self):
        self.assertEqual(unique_domains(["a@Gmail.COM", "b@gmail.com"]), {"gmail.com"})

    def test_skips_entries_without_at(self):
        self.assertEqual(unique_domains(["not-an-email", "x@outlook.com", ""]), {"outlook.com"})

    def test_empty_list_returns_empty_set(self):
        self.assertEqual(unique_domains([]), set())

    def test_does_not_modify_input(self):
        emails = ["a@X.com", "b@x.com"]
        unique_domains(emails)
        self.assertEqual(emails, ["a@X.com", "b@x.com"])

    def test_uses_set_comprehension(self):
        tree = ast.parse(textwrap.dedent(inspect.getsource(unique_domains)))
        self.assertTrue(
            any(isinstance(node, ast.SetComp) for node in ast.walk(tree)),
            "Solve this with a set comprehension: {... for ...}",
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
