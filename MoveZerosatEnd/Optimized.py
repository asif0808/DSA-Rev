def MoveZeros(nums):
    pos=0
    for i in range(len(nums)):
        if nums[i]!=0:
            nums[pos],nums[i]=nums[i],nums[pos]
            pos+=1
    return nums
print(MoveZeros([2,1,0,0,12]))