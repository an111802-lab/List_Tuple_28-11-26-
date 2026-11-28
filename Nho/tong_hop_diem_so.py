from typing import List
with open("FILE01.INP", "r", encoding="utf-8") as f:
    n = int(f.readline())
    a = list(map(int, f.readline().split()))

tong = sum(a)
lon_nhat = max(a)
nho_nhat = min(a)

with open("FILE01.OUT", "w", encoding="utf-8") as f:
    f.write(str(tong) + "\n")
    f.write(str(lon_nhat) + "\n")
    f.write(str(nho_nhat) + "\n")
