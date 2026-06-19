#split the numbers
nums=[89,78,45,8,0]
def split(nums):
    if len(nums)<=1:
        return nums
    l=len(nums)
    left=nums[:l//2]
    right=nums[l//2:]
    print(split(left),split(right))
    return nums
print(split(nums))

    