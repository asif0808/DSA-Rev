def RevInPlace(data):
    data=list(data)
    left,right=0,len(data)-1
    while left<right:
        data[left],data[right]=data[right],data[left]
        left+=1
        right-=1
    return ''.join(data)
print(RevInPlace("Hello"))