def MajorityEle(nums):
    count=0
    element=None
    for num in nums:
        if count==0:
            element=num
        count+=1 if num==element else -1
    return element
print(MajorityEle([2,2,1,1,1,2,2]))