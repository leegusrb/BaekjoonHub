import sys
input = sys.stdin.readline

N = int(input())

if N % 2 == 0:
    dp = [0] * (N + 1)
    dp[0] = 1
    dp[2] = 3
    for i in range(4, N + 1, 2):
        dp[i] = 3 * dp[i - 2]
        for j in range(i - 4, -1, -2):
            dp[i] += 2 * dp[j]
    print(dp[N])
else:
    print(0)