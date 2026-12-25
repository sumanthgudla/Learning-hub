"""
Problem: Use Counter for top-k words

Given some text and a number k, return the k most common words as
(word, count) pairs, most common first.

  - Ignore case and punctuation: "The", "the" and "the," are one word.
  - Words with the same count keep the order they first appear in.
  - If there are fewer than k different words, return them all.

    top_k_words("the cat and the hat and the bat", 2) -> [("the", 3), ("and", 2)]

Write your logic in top_k_words(), then run this file to see the results.
"""
import ast
import inspect
import textwrap
import unittest
from collections import Counter



def top_k_words(text, k):
    words_list=text.split()
    words= [word.lower() for word in words_list] 
    freq_words=dict(Counter(words))
    sorted_freq=sorted(freq_words.items(),key=lambda x : x[1],reverse=True)
    res=[]
    count=0
    for word,freq in sorted_freq:
        if count<k:
            res.append((word,freq))
        count+=1
    return res
    


class TestTopKWords(unittest.TestCase):
    def test_top_two(self):
        self.assertEqual(
            top_k_words("the cat and the hat and the bat", 2),
            [("the", 3), ("and", 2)],
        )

    def test_ignores_case_and_punctuation(self):
        self.assertEqual(
            top_k_words("Hello, hello! HELLO. world", 2),
            [("hello", 3), ("world", 1)],
        )

    def test_ties_keep_first_appearance_order(self):
        self.assertEqual(
            top_k_words("pear apple fig apple pear fig kiwi", 3),
            [("pear", 2), ("apple", 2), ("fig", 2)],
        )

    def test_fewer_words_than_k(self):
        self.assertEqual(top_k_words("x y x", 10), [("x", 2), ("y", 1)])

    def test_empty_text(self):
        self.assertEqual(top_k_words("", 3), [])

    def test_uses_counter(self):
        tree = ast.parse(textwrap.dedent(inspect.getsource(top_k_words)))
        called = {
            getattr(node.func, "id", None) or getattr(node.func, "attr", None)
            for node in ast.walk(tree)
            if isinstance(node, ast.Call)
        }
        self.assertIn("Counter", called, "Count the words with collections.Counter")


if __name__ == "__main__":
    unittest.main(verbosity=2)
