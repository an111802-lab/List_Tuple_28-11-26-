from typing import List
n=int(input())
a=list(map(int,input().split()))
xoa3=[x for x in a if x%3!=0]
xoa5=[x for x in xoa3 if x%5!=0]
print(*xoa3)
print(*xoa5)