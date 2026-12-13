def min_cost(n, cost, roads):
    graph = [[] for _ in range(n)]
    for u, v in roads:
        graph[u].append((v, cost[u]))
        graph[v].append((u, cost[v]))

    dist = [float('inf')] * n
    used = [False] * n
    dist[0] = 0

    for _ in range(n):
        min_d = float('inf')
        v = -1
        for i in range(n):
            if not used[i] and dist[i] < min_d:
                min_d = dist[i]
                v = i

        if v == -1:
            break

        used[v] = True

        for to, w in graph[v]:
            if dist[v] + w < dist[to]:
                dist[to] = dist[v] + w

    return dist[n - 1] if dist[n - 1] != float('inf') else -1


n = int(input())
cost = list(map(int, input().split()))
m = int(input())
roads = []
for _ in range(m):
    u, v = map(int, input().split())
    roads.append((u - 1, v - 1))

print(min_cost(n, cost, roads))
