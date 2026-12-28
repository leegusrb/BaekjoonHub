import sys
input = sys.stdin.readline

N = int(input())
A = list(map(int, input().split()))

dp = [1] * N
prev = [-1] * N

for i in range(N):
    for j in range(i):
        if A[j] < A[i]:
            if dp[i] < dp[j] + 1:
                dp[i] = dp[j] + 1
                prev[i] = j

print(max(dp))

cur = dp.index(max(dp))
res = []

while cur != -1:
    res.append(A[cur])
    cur = prev[cur]

res.reverse()

for v in res:
    print(v, end=" ")