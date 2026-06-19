nums=list(map(int,input().split()))
curr_min=float('inf')
for i in range(len(nums)):
    if curr_min>nums[i]:
        curr_min=nums[i]
print(curr_min)

#find even negative and even positive
num=3
if num%2==0:
    if num>1:
        print("even positive")
    else:
        print("even negative")
else:
    if num>0:
        print("odd positive")
    else:
        print("odd negative")


# using logical operators 
num =2
if num%2==0 and num>1:
    print("even positive")
elif num%2==0 and num<0:
    print("even negative")
elif num%2==1 and num>1:
    print("odd positive")
elif num%2==1  and num<1:
    print("odd negative")

# find super number
num =2
if num%2==0 and num>1:
    print("even positive")
    if 100%num==0:
        print("super number")
elif num%2==0 and num<0:
    print("even negative")
elif num%2==1 and num>1:
    print("odd positive")
elif num%2==1  and num<1:
    print("odd negative")

