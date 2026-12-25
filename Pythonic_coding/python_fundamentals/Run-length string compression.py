s = 'abbbcdddd'
decompressed_word=''
count=1
for i in range(1,len(s)):
    if s[i]!=s[i-1]:
        decompressed_word=decompressed_word+s[i-1]+str(count)
        count=1
    else:
        count+=1
decompressed_word=decompressed_word+s[i-1]+str(count)
print(decompressed_word)
    