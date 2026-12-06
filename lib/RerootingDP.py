from typing import Callable
from collections import deque
mod = 998244353

class Monoid():
    count = 1

def merge(a:Monoid, b:Monoid) -> Monoid:
    c = Monoid()
    c.count = a.count * (b.count + 1)
    c.count %= mod
    return c

class RerootingDP():
    def __init__(self, N:int, e:Callable, op:Callable) -> None:
        self.N = N
        self.e = e
        self.op = op
        self.tree = [[] for _ in range(N)]
        self.dp = [[] for _ in range(N)]
        self.ans = [0] * N

    def add_edge(self, u:int, v:int) -> None:
        self.tree[u].append(v)
        self.tree[v].append(u)

    def build(self) -> None:
        self._dfs()
        self._bfs()

    def _dfs(self) -> None:
        stack = [(0, -1, -1)]
        visited = [False] * self.N
        while stack:
            u, p, id = stack.pop()
            if visited[u]:
                if p == -1:
                    continue
                res = self.e()
                for i, v in enumerate(self.tree[u]):
                    if v == p:
                        continue
                    res = self.op(res, self.dp[u][i])
                self.dp[p][id] = res
            else:
                visited[u] = True
                stack.append((u, p, id))
                for i, v in enumerate(self.tree[u]):
                    self.dp[u].append(self.e())
                    if v == p:
                        continue
                    stack.append((v, u, i))

    def _bfs(self) -> None:
        Q = deque()
        Q.append((0, -1, self.e()))
        while Q:
            u, p, dp_p = Q.popleft()
            for i, v in enumerate(self.tree[u]):
                if v == p:
                    self.dp[u][i] = dp_p
            dp_l = [self.e()] * (len(self.tree[u]) + 1)
            dp_r = [self.e()] * (len(self.tree[u]) + 1)
            for i in range(len(self.tree[u])):
                dp_l[i + 1] = self.op(dp_l[i], self.dp[u][i])
            for i in range(len(self.tree[u]) - 1, -1, -1):
                dp_r[i] = self.op(dp_r[i + 1], self.dp[u][i])
            self.ans[u] = dp_l[-1].count
            for i, v in enumerate(self.tree[u]):
                if v == p:
                    continue
                dp_v = self.e()
                dp_v.count = dp_l[i].count * dp_r[i + 1].count % mod
                Q.append((v, u, dp_v))

N, M = map(int,input().split())
mod = M
RDP = RerootingDP(N, Monoid, merge)
for _ in range(N - 1):
    x, y = map(int,input().split())
    x -= 1
    y -= 1
    RDP.add_edge(x, y)
RDP.build()
for i in range(N):
    print(RDP.ans[i])