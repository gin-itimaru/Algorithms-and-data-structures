def get_closure(n, reach):
    for k in range(n):
        for i in range(n):
            for j in range(n):
                if reach[i][k] == 1 and reach[k][j] == 1:
                    reach[i][j] = 1
    return reach


n = int(input())
matrix = [list(map(int, input().split())) for _ in range(n)]
ans = get_closure(n, matrix)

for row in ans:
    print(*row)
