from sys import setrecursionlimit
setrecursionlimit(100000)

def dfs(start):
    visited[start] = True
    for v in graph[start]:
        if not visited[v]:
            dfs(v)

n, m = map(int, input().split())
graph = {i + 1: set() for i in range(n)}
for i in range(m):
    u, v = map(int, input().split())
    graph[u].add(v)
    graph[v].add(u)

visited = [False] * (n + 1)
dfs(1)

ok = (m == n - 1)
for v in range(1, n + 1):
    if not visited[v]:
        ok = False

if ok:
    print("YES")
else:
    print("NO")

