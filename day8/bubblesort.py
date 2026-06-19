def BubbleSort(nums):
    L=len(nums)
    c=0
    for j in range(L):
        swapped=False
        for i in range(L-1-j):
            if nums[i] > nums[i+1]:
                c+=1
                nums[i],nums[i+1]=nums[i+1],nums[i]
                swapped=True
            print(i,j,nums)
        if not swapped:
            break
    return nums
        
            
nums=list(range(5))
print(BubbleSort(nums))