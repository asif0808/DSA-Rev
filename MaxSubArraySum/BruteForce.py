def MaxSubArray(nums):
    max_sum=nums[0]
    n=len(nums)
    for i in range(n):
        current_sum=0
        for j in range(i,n):
            current_sum+=nums[j]
            max_sum=max(current_sum,max_sum)
    return max_sum
print(MaxSubArray([-2,1,-3,4,-1,2,1,-5,4]))
