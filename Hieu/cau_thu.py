from collections import Counter
n=int(input())
a=list(map(int,input().split()))
cnt=Counter(a)
f=max(cnt.values())
ans=sorted([k for k,v in cnt.items() if v==f])
print(*ans)