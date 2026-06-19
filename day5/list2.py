#printing square of all numbers
#sum of square of all numbers
nums =input("enter ur input:").split()
s=0
for i in nums:
    x=(int(i)*int(i))
    s+=x
    print(x)
print(s)

#print all unique pair combinations in th string
nums=input().split(",")
l=len(nums)
for j in range(1):
    for i in range(j+1,1):
        print(nums[0],nums[i])