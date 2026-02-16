a=[2,11,15,7]
target=9
seen={}
for i,num in enumerate(a):
    remaining=target-num
    if remaining in seen:
        print("indices are: ",seen[remaining],i)
    seen[num]=i