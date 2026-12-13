def get_route(matrix, start, end):
    n = len(matrix)
    used = [False] * n
    dist = [float('inf')] * n
    prev = [-1] * n
    dist[start] = 0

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

        for to in range(n):
            if matrix[v][to] >= 0:
                new_d = dist[v] + matrix[v][to]
                if new_d < dist[to]:
                    dist[to] = new_d
                    prev[to] = v

    if dist[end] == float('inf'):
        return [-1]

    path = []
    curr = end
    while curr != -1:
        path.append(curr + 1)
        curr = prev[curr]

    return path[::-1]


n, s, f = map(int, input().split())
matrix = [list(map(int, input().split())) for _ in range(n)]
print(*get_route(matrix, s - 1, f - 1))
