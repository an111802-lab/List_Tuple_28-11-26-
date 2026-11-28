from typing import List
n=int(input())
a=list(map(int,input().split()))
am=[x for x in a if x<0]
so0=[x for x in a if x==0]
duong=[x for x in a if x>0]
print(*am,*so0,*duong)