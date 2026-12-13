def find_min_path(n, dist):
    for k in range(n):
        for i in range(n):
            for j in range(n):
                if dist[i][k] + dist[k][j] < dist[i][j]:
                    dist[i][j] = dist[i][k] + dist[k][j]
    for i in range(n):
        if dist[i][i] < 0:
            return -1
    ans = float('inf')
    for i in range(n):
        for j in range(n):
            if i != j and dist[i][j] < ans:
                ans = dist[i][j]

    return ans


n = int(input())
matrix = [list(map(int, input().split())) for _ in range(n)]
print(find_min_path(n, matrix))
