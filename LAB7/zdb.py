import sys
import heapq
from array import array

INF = 2009000999

def tokens():
    for line in sys.stdin:
        for tok in line.split():
            yield int(tok)

def get_dist(n, head, to, weight, nxt, start):
    dist = [INF] * n
    dist[start] = 0
    pq = [(0, start)]

    while pq:
        d, v = heapq.heappop(pq)
        if d > dist[v]:
            continue
        e = head[v]
        while e != -1:
            u = to[e]
            nd = d + weight[e]
            if nd < dist[u]:
                dist[u] = nd
                heapq.heappush(pq, (nd, u))
            e = nxt[e]

    return dist

def solve():
    it = tokens()
    try:
        num = next(it)
    except StopIteration:
        return

    for _ in range(num):
        n = next(it)
        m = next(it)

        head = array('i', [-1]) * n
        to = array('i', [0]) * (2 * m)
        weight = array('i', [0]) * (2 * m)
        nxt = array('i', [0]) * (2 * m)

        edge_idx = 0
        for _ in range(m):
            u = next(it)
            v = next(it)
            w = next(it)

            to[edge_idx] = v
            weight[edge_idx] = w
            nxt[edge_idx] = head[u]
            head[u] = edge_idx
            edge_idx += 1

            to[edge_idx] = u
            weight[edge_idx] = w
            nxt[edge_idx] = head[v]
            head[v] = edge_idx
            edge_idx += 1

        start = next(it)
        res = get_dist(n, head, to, weight, nxt, start)
        sys.stdout.write(' '.join(map(str, res)) + '\n')

solve()
