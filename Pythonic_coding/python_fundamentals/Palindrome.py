s='Too1 hot to hoot'
s=s.split(' ')
s=''.join(s).lower()
chars=list(s)
low=0
high=len(chars)-1
is_not_palindrome=False
while(low<high):
    if(chars[low]!=chars[high]):
        is_not_palindrome=True
        break
    low+=1
    high-=1
if(is_not_palindrome):
    print(s+" is not plaindrome")
else:
    print("is palindrome word")