import sys
from collections import deque
input = sys.stdin.readline

N = int(input())
K = int(input())
board = [[0] * (N + 1) for _ in range(N + 1)]
x = 1
y = 1
dir = 1 # 0, 1, 2, 3
dx = [-1, 0, 1, 0]
dy = [0, 1, 0, -1]
Q = deque()
Q.append((x, y))
board[x][y] = 2

for _ in range(K):
    r, c = map(int, input().split())
    board[r][c] = 1

L = int(input())

dir_info = deque()
for _ in range(L):
    X, C = input().split()
    dir_info.append((int(X), C))

t = 0
next_time, next_dir = dir_info.popleft()
while True:
    t += 1
    x += dx[dir]
    y += dy[dir]

    if x == 0 or x == N + 1 or y == 0 or y == N + 1 or board[x][y] == 2:
        break

    if board[x][y] == 0:
        delx, dely = Q.popleft()
        board[delx][dely] = 0
    Q.append((x, y))
    board[x][y] = 2

    if next_time == t:
        if next_dir == 'L':
            dir -= 1
        else:
            dir += 1
        dir %= 4
        if dir_info:
            next_time, next_dir = dir_info.popleft()


print(t)