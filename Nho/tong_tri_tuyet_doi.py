from typing import List
import math
n=int(input())
a=list(map(int,input().split()))
print(sum(abs(x) for x in a))