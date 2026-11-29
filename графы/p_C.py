n, m = map(int, input().split())
graph = {i + 1: set() for i in range(n)}

for i in range(m):
    u, v = map(int, input().split())
    if u != v:
        graph[u].add(v)
        graph[v].add(u)

ok = True
for v in range(1, n + 1):
    if len(graph[v]) != n - 1:
        ok = False

if ok:
    print("YES")
else:
    print("NO")


