from collections import Counter

w = ["apple", "banana", "apple", "orange", "banana", "apple"]
freq_words = Counter(w)

for word, _ in freq_words.most_common():
    print(word)
