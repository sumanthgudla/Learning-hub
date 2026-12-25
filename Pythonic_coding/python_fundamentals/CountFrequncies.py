from collections import Counter
Input=['apple', 'banana', 'apple', 'orange', 'banana', 'banana']
freq_dict=dict(Counter(Input))
print(freq_dict)
freq_counter={}
for word in Input:
    freq_dict[word]=freq_dict.get(word,0)+1
print(freq_dict)