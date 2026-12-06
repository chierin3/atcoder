N = int(input())
A = [list(map(int,input().split())) for _ in range(N)]
S = 1 << N
scores = [0] * S
for s in range(S):
    score = 0
    group = []
    for i in range(N):
        if (s >> i) & 1:
            group.append(i)
    for i in range(len(group) - 1):
        for j in range(i + 1, len(group)):
            score += A[group[i]][group[j]]
    scores[s] = score
dp = [0] * S
for i in range(2, N + 1):
    for s in range(S):
        if bin(s).count("1") != i:
            continue
        t = s
        while t:
            dp[s] = max(dp[s], dp[s ^ t] + scores[t])
            t = (t - 1) & s
print(max(dp))