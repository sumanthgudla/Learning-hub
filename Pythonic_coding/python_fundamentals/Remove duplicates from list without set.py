arr =[ 1,2,2,3,3,3,4,5,5,6]
freq={}
final_list=[]
for num in arr:
    if num not in freq:
        final_list.append(num)
        freq[num] = 1
    else:
        freq[num]=freq.get(num,0)+1
print(final_list)
        
    