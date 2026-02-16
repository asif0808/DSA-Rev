def ReverseInPlace(data):
    left=0
    right=len(data)-1
    while left<right:
        data[left],data[right]=data[right],data[left]
        # Swap works only on mutable types.
        left+=1
        right-=1
    return data
print(ReverseInPlace(["h","e","l","l","0"]))
