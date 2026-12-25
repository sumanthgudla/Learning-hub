s = "geEksforGEeks"
unique_chars=set()
unique_chars_list=[]
for ch in s:
    if ch not in unique_chars:
        unique_chars.add(ch)
        unique_chars_list.append(ch)
print(unique_chars_list,unique_chars)
        
