#min and max
nums=input().split()
print(nums)
for i in range(len(nums)):
    nums[i]=int(nums[i])
print(nums)

#multiplying list with integers:
nums=input().split()
print(nums)
for i in range(len(nums)):
    nums[i]=int(nums[i])*2
print(nums)

# mutliply odd indexes with 3 and even indexes with 2
#method-1:
nums=input().split()
print(nums)
for i in range(len(nums)):
    nums[i]=int(nums[i])
    if i%2==0:
        print(nums[i]*2)
    else:
        print(nums[i]*3)

#method-2:
nums=input().split()
print(nums)
for i in range(len(nums)):
    if i%2==0:
        nums[i]=int(nums[i])*2
    else:
        nums[i]=int(nums[i])*3
print(nums)


#multliply square indexes with 2
nums=list(map(int,input().split()))
print(nums)
for i in range(1,len(nums)):
    if i*i>=len(nums):
        break
    nums[i*i]=nums[i*i]**2 
print(nums)