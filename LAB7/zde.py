def min_time(n, start, end, routes):
    graph = [[] for _ in range(n)]
    for u, t_dep, v, t_arr in routes:
        graph[u].append((t_dep, v, t_arr))

    time = [float('inf')] * n
    used = [False] * n
    time[start] = 0

    for _ in range(n):
        min_t = float('inf')
        v = -1
        for i in range(n):
            if not used[i] and time[i] < min_t:
                min_t = time[i]
                v = i

        if v == -1:
            break

        used[v] = True

        for t_dep, to, t_arr in graph[v]:
            if time[v] <= t_dep and t_arr < time[to]:
                time[to] = t_arr

    return time[end] if time[end] != float('inf') else -1


n = int(input())
d, v = map(int, input().split())
r = int(input())
routes = []
for _ in range(r):
    u, t1, to, t2 = map(int, input().split())
    routes.append((u - 1, t1, to - 1, t2))

print(min_time(n, d - 1, v - 1, routes))
