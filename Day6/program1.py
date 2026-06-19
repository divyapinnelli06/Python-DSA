#reversal of list
'''#method-1
nums=input().split(",")
l=len(nums)
nums.reverse()
for i in range(1):
    for j in range(i+1,l):
        print(nums[i],nums[j])


#method-2:
nums=input().split(",")
l=len(nums)
nums=nums[::-1]
for i in range(1):
    for j in range(i+1,l):
        print(nums[i],nums[j])

#method-3
nums= input().split()
l = len(nums)
list2=[]
for i in range(l):
    print(nums[l+i])

nums= input().split()
l = len(nums)
list2=[]
for i in range(l):
    print(nums[l-i-1])

#method-4
nums = input().split()
L=len(nums)
list2=[]
for i in range(1,L+1):
   list2.append(nums[L-i])
print(list2)'''

#palindrome program
s=input("enter a word:")
reverse_text = s[::-1]
if s==reverse_text:
    print("palindrome")
else:
    print("Not a palindrome")

#reverse pairs
nums = input().split()
L=len(nums)
list2=[]
for i in range(1,L+1):
   list2.append(nums[L-i])
nums=list2
for i in range(L):
    for j in range(i+1,L):
        print(nums[i],nums[j])