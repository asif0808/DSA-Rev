# You are given two sorted arrays nums1 and nums2, and two integers m and n representing the number of valid elements in each.

# Merge nums2 into nums1 as one sorted array.

# ⚠️ nums1 has enough extra space at the end to hold elements of nums2.
def MergeSortedArray(nums1,m,nums2,n):
    temp=[]
    for i in range(m):
        temp.append(nums1[i])
    for i in range(n):
        temp.append(nums2[i])
    temp.sort()
    for i in range(m+n):
        nums1[i]=temp[i]
    return nums1
print(MergeSortedArray([1,2,3,0,0,0],3,[2,5,6], n = 3))
    