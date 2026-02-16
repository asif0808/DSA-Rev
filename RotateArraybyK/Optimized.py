def RotateByk(nums,k):
    n=len(nums)
    k%=n
    # reverse entire array
    nums.reverse()
    # reverse first k element
    nums[:k]=reversed(nums[:k])
    # reverse last k element
    nums[k:]=reversed(nums[k:])
    return nums
print(RotateByk([1,2,3,4,5,6,7,8],5))