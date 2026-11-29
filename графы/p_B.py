n = int(input())
u = [[int(i) for i in input().split()] for i in range(n)]
ins = []
outs = []

for i in range(n):
    cnt_in = 0
    cnt_out = 0
    for j in range(n):
        cnt_in += u[j][i]
        cnt_out += u[i][j]
    if cnt_in == 0:
        ins.append(i + 1)
    if cnt_out == 0:
        outs.append(i + 1)

print(len(ins))
for v in ins:
    print(v)
print(len(outs))
for v in outs:
    print(v)
