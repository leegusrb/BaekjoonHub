import sys
input = sys.stdin.readline

INF = 10e7
V, E = map(int, input().split())
dist = [[INF] * (V + 1) for _ in range(V + 1)]

for _ in range(E):
    a, b, c = map(int, input().split())
    dist[a][b] = c

for k in range(1, V + 1):
    for i in range(1, V + 1):
        for j in range(1, V + 1):
            dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j])

mn = INF
for i in range(1, V + 1):
    if dist[i][i] != INF:
        mn = min(mn, dist[i][i])

if mn == INF:
    print(-1)
else:
    print(mn)