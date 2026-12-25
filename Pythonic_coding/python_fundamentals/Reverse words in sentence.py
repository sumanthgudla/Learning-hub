s = "i.like.this.program.very.much" 
s=s.split('.')[::-1]
print(s)
s='.'.join(s)
print(s)