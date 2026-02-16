# ✅ Problem Statement (Interview Wording)

# Given a sorted array nums, remove the duplicates in-place such that each element appears only once.
# Return the new length k of the array.
def RemoveDupl(nums):
    temp=[]
    for num in nums:
        if num not in temp:
            temp.append(num)
    for i in range(len(temp)):
        nums[i]=temp[i]
    print(nums)
    return len(temp)
print(RemoveDupl(nums = [1,1,2,2,3]))