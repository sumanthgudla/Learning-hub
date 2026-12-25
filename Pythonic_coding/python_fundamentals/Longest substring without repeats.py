s = "geeksforgeeks"
unique_set=set()
max_length=0
length=0
for ch in s:
    if ch not in unique_set:
        unique_set.add(ch)
        length=len(unique_set)
        if length>max_length:
            max_length=length       
    else:
        unique_set=set()
        length=0
print(max_length)