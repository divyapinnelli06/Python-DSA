#Anagram
'''s=input("enter a word:").lower()
s1=input("enter a word:").lower()

if sorted(s)==sorted(s1):
    print("Anagram")
else:
    print("Not a Anagram")'''

#prime numbers
n=int(input())
c=0
for i in range(2,int(n**0.50)+1):
    if n%i==0:
        c+=1
        break
print(c+1,n)
if c==0:
    print("prime")
else:
    print("Not prime")
