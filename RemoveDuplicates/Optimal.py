def RemoveDupl(nums):
    if not nums:
        return 0
    i=0
    for j in range(1,len(nums)):
        if nums[i]!=nums[j]:
            i+=1
            nums[i]=nums[j]
    print(i+1)
RemoveDupl([1,1,2,2,3])