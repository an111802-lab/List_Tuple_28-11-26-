from typing import List
n=int(input())
a=list(map(int,input().split()))
i=0
j=1
cnt=0
while i<n-1:
    if a[i] > a[j]:
        cnt+=1
    j+=1
    if j==n:
        i+=1
        j=i+1
print(cnt)
