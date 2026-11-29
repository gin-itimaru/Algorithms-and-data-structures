from collections import deque

INF = 10 ** 9
n = int(input())

graph = {i + 1: set() for i in range(n)}
for i in range(n):
    ls = input().split()
    for j in range(len(ls)):
        if ls[j] == '1':
            graph[i + 1].add(j + 1)

s, t = map(int, input().split())

dist = [INF] * (n + 1)
dist[s] = 0
pred = [-1] * (n + 1)

q = deque([s])
while q:
    node = q.popleft()
    for neighbor in graph[node]:
        if dist[neighbor] == INF:
            dist[neighbor] = dist[node] + 1
            pred[neighbor] = node
            q.append(neighbor)

if dist[t] == INF:
    print(-1)
elif dist[t] == 0:
    print(0)
else:
    print(dist[t])
    path = [t]
    ver = pred[t]
    while ver != -1:
        path.append(ver)
        ver = pred[ver]
    print(*path[::-1])
