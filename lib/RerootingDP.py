from typing import Callable
from collections import deque

class Monoid():
    count = 0
    dist = 0

def merge(a:Monoid, b:Monoid) -> Monoid:
    c = Monoid()
    c.count = a.count + b.count
    c.dist = a.dist + b.dist
    return c

def add_root(a:Monoid) -> Monoid:
    c = Monoid()
    c.count = a.count + 1
    c.dist = a.dist + c.count
    return c

class RerootingDP():
    def __init__(self, N:int, e:Monoid, merge:Callable, add_root:Callable) -> None:
        self.N = N
        self.e = e
        self.merge = merge
        self.add_root = add_root
        self.tree = [[] for _ in range(N)]
        self.dp = [[] for _ in range(N)]

    def add_edge(self, u:int, v:int) -> None:
        self.tree[u].append(v)
        self.tree[v].append(u)

    def build(self) -> None:
        self._dfs()
        self._bfs()
    
    def get(self, u:int) -> Monoid:
        res = self.e()
        for i, v in enumerate(self.tree[u]):
            res = self.merge(res, self.dp[u][i])
        return res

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
                    res = self.merge(res, self.dp[u][i])
                self.dp[p][id] = self.add_root(res)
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
                dp_l[i + 1] = self.merge(dp_l[i], self.dp[u][i])
            for i in range(len(self.tree[u]) - 1, -1, -1):
                dp_r[i] = self.merge(self.dp[u][i], dp_r[i + 1])
            for i, v in enumerate(self.tree[u]):
                if v == p:
                    continue
                dp_v = self.merge(dp_l[i], dp_r[i + 1])
                Q.append((v, u, self.add_root(dp_v)))

N = int(input())
RDP = RerootingDP(N, Monoid, merge, add_root)
for _ in range(N - 1):
    u, v = map(int,input().split())
    u -= 1
    v -= 1
    RDP.add_edge(u, v)
RDP.build()
for i in range(N):
    print(RDP.get(i).dist)