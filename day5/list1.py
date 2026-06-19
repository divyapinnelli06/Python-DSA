#sum of all  numbers
nums = input()
s="0"
for i in nums:
    if i.isdigit():
        s+=i
print(s)


nums = input()
s=0
for i in nums:
    if i.isdigit():
        s+= int(i)
print(s)



#product of numbers

nums = input()
s=1
for i in nums:
   if i.isdigit(): 
    s*= int(i)
print(s)



#count of target  among all numbers
nums=input("enter ur input")
t=int(input("enter ur target input"))
c=0
for i in nums:
  if i.isdigit() and int(i)==t:
    c+=1
print(c)
