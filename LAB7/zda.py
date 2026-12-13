def find_path(matrix, start, end):
    n = len(matrix)
    used = [False] * n
    dist = [float('inf')] * n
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
                if dist[v] + matrix[v][to] < dist[to]:
                    dist[to] = dist[v] + matrix[v][to]

    return dist[end] if dist[end] != float('inf') else -1


n, s, f = map(int, input().split())
matrix = [list(map(int, input().split())) for _ in range(n)]
print(find_path(matrix, s - 1, f - 1))
