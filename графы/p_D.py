from sys import setrecursionlimit
setrecursionlimit(100000)

n, s = map(int, input().split())
w = [input().split() for i in range(n)]

graph = {i + 1: set() for i in range(n)}
for i in range(n):
    for j in range(n):
        if w[i][j] == '1':
            graph[i + 1].add(j + 1)

visited = [False] * (n + 1)

def dfs(start):
    visited[start] = True
    for v in graph[start]:
        if not visited[v]:
            dfs(v)

dfs(s)
print(visited.count(True))
