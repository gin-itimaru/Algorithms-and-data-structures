n = int(input())
u = [[int(i) for i in input().split()] for i in range(n)]
ans = "YES"

for i in range(n):
    for j in range(n):
        if i == j and u[i][j] != 0:
            ans = "NO"
        if u[i][j] != u[j][i]:
            ans = "NO"

print(ans)
