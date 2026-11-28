n, q = map(int, input().split())
a = list(map(int, input().split()))
for _ in range(q):
    u, v = map(int, input().split())
    a[u - 1], a[v - 1] = a[v - 1], a[u - 1]
print(*a)