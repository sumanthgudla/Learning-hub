from collections import Counter
a='listen'
b='silent'
first_word_freq=dict(Counter(a))
second_word_freq=dict(Counter(b))
if (first_word_freq==second_word_freq):
    print("Anagrams")
else:
    print("No")
