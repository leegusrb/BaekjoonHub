import sys
input = sys.stdin.readline

N, M, B = map(int, input().split())

grid = [list(map(int, input().split())) for _ in range(N)]

mx = max(map(max, grid))
mn = min(map(min, grid))

time = sys.maxsize
height = 0
for h in range(mn, mx + 1):
    t = 0
    inv = B
    for i in range(N):
        for j in range(M):
            cur = grid[i][j]

            if cur > h:
                t += (cur - h) * 2
            else:
                t += h - cur

            inv += cur - h

    if inv >= 0 and t <= time:
        time = t
        height = h

print(time, height)