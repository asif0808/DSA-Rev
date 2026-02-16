# You are given a non-empty array of digits representing a non-negative integer.
# Add 1 to the integer and return the resulting array of digits.
# Input:  [1,2,3]
# Output: [1,2,4]
def PlusOne(digits):
    nums=int(''.join(map(str,digits)))
    nums+=1
    result=list(map(int,str(nums)))
    print(result)
PlusOne([9,9,9])