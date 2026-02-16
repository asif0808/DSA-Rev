def CheckDuplicates(nums):
    return len(nums)!=len(set(nums))
print(CheckDuplicates([1,2,5,3,4]))