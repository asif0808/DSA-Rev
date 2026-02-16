# The majority element is the element that appears more than ⌊n/2⌋ times.
# You may assume that a majority element always exists.
def MajorityElement(nums):
    for num in nums:
        if nums.count(num)>len(nums)//2:
            return num
print(MajorityElement([2,2,1,1,1,2,2]))
        
