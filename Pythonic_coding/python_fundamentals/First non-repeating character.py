s="geeksforgeeks"
from collections import Counter
freq_chars=Counter(s)
for ch in s:
    if freq_chars[ch]== 1:
        print(ch)
        break
