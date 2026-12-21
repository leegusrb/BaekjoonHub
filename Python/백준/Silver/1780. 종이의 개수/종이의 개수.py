import sys
input = sys.stdin.readline

N = int(input())

mat = [list(map(int, input().split())) for _ in range(N)]

res = [0, 0, 0]

def same(size, x, y):
    num = mat[x][y]
    flag = False

    for i in range(size):
        for j in range(size):
            if mat[x + i][y + j] != num:
                flag = True
                break

        if flag:
            break

    if not flag:
        res[num + 1] += 1
    else:
        size = size // 3

        for i in range(3):
            for j in range(3):
                same(size, x + (size * i), y + (size * j))


same(N, 0, 0)
print(res[0])
print(res[1])
print(res[2])