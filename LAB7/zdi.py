def find_canteen(n, dist):
   
    for k in range(n):
        for i in range(n):
            for j in range(n):
                if dist[i][k] + dist[k][j] < dist[i][j]:
                    dist[i][j] = dist[i][k] + dist[k][j]

    best_node = 0
    min_max_dist = float('inf')

    for i in range(n):
        cur_max = max(dist[i])
        if cur_max < min_max_dist:
            min_max_dist = cur_max
            best_node = i

    return best_node + 1

n, m = map(int, input().split())
INF = float('inf')
dist = [[INF] * n for _ in range(n)]

for i in range(n):
    dist[i][i] = 0

for _ in range(m):
    u, v, w = map(int, input().split())
    u -= 1
    v -= 1
    if w < dist[u][v]:
        dist[u][v] = w
        dist[v][u] = w

print(find_canteen(n, dist))
