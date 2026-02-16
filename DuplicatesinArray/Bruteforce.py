# Given an integer array nums, return True if any value appears at least twice,
# and return False if every element is distinct
def Duplicates(nums):
    for i in range(len(nums)):
        for j in range(i+1,len(nums)):
            # print(nums[i],nums[j]) all possible pairs
            # print(nums[i:j+1]) all possible subsets
            if nums[i]==nums[j]:
                return True
    return False
print(Duplicates([1,2,1,4,3]))