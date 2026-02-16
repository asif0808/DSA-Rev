# BruteForce
a=[2,11,15,7]
target=9
n=len(a)
for i in range(n):
    for j in range(i+1,n):
        # print(a[i],a[j]) all possible pairs
        if a[i]+a[j]==target:
            print("Indices are: ",i,j)