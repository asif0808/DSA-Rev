# Input: nums = [0,1,0,3,12]
# Output: [1,3,12,0,0]
nums=[0,1,0,3,12]
temp=[]
for num in nums:
    if num==0:
        temp.append(num)
        nums.remove(num)
nums.extend(temp)
print(nums)