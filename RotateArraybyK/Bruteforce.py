def rotate(nums,k):
    n=len(nums)
    k%=n
    temp=[0]*n
    for i in range(n):
        temp[(i+k)%n]=nums[i]
        print(temp)
    nums[:]=temp
    return nums
print(rotate([1,2,3,4,5,6,7,8],k=3))
    