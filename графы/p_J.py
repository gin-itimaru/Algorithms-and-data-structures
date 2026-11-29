import sys

data = sys.stdin.read().split()
n = int(data[0])
m = int(data[1])

graph = {i + 1: set() for i in range(n)}
idx = 2
for i in range(m):
    u = int(data[idx])
    v = int(data[idx + 1])
    graph[u].add(v)
    idx += 2

perm = [int(data[idx + i]) for i in range(n)]
visited = [False] * (n + 1)

ok = True
for u in perm:
    visited[u] = True
    for v in graph[u]:
        if visited[v]:
            ok = False

if ok:
    print("YES")
else:
    print("NO")

