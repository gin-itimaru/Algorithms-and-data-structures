from sys import setrecursionlimit, stdin
setrecursionlimit(200000)

data = stdin.read().split()
n = int(data[0])
m = int(data[1])

graph = {i + 1: set() for i in range(n)}
idx = 2
for i in range(m):
    u = int(data[idx])
    v = int(data[idx + 1])
    graph[u].add(v)
    graph[v].add(u)
    idx += 2

visited = [False] * (n + 1)
comps = []

def dfs(start, comp):
    visited[start] = True
    comp.append(start)
    for v in graph[start]:
        if not visited[v]:
            dfs(v, comp)

for i in range(1, n + 1):
    if not visited[i]:
        comp = []
        dfs(i, comp)
        comps.append(comp)

print(len(comps))
for comp in comps:
    print(len(comp))
    print(*comp)
