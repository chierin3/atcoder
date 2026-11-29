from sortedcontainers import SortedList

class ConvexHullTrick:
    def __init__(self, maximizing=True):
        self.lines = SortedList(key=lambda line: (line[0], line[1], line[2]))
        self.sign = 1 if maximizing else -1

    def add_line(self, a, b, i):
        a *= self.sign
        b *= self.sign
        if len(self.lines) > 1:
            idx = self.lines.bisect_left((a, b, i))
            if 0 < idx < len(self.lines):
                prev_line = self.lines[idx - 1]
                next_line = self.lines[idx]
                if self._is_bad(prev_line, (a, b, i), next_line):
                    return
            self.lines.add((a, b, i))
            while idx - 2 >= 0 and self._is_bad(self.lines[idx - 2], self.lines[idx - 1], (a, b, i)):
                self.lines.pop(idx - 1)
                idx -= 1
            while idx + 2 < len(self.lines) and self._is_bad((a, b, i), self.lines[idx + 1], self.lines[idx + 2]):
                self.lines.pop(idx + 1)
        else:
            self.lines.add((a, b, i))

    def _is_bad(self, line1, line2, line3):
        return (line3[1] - line1[1]) * (line1[0] - line2[0]) <= (line2[1] - line1[1]) * (line1[0] - line3[0])
    
    def query(self, x):
        l = 0
        r = len(self.lines) - 1
        while l < r:
            m = (l + r) // 2
            if self._evaluate(self.lines[m], x) <= self._evaluate(self.lines[m + 1], x):
                l = m + 1
            else:
                r = m
        return self.lines[l]
    
    def _evaluate(self, line, x):
        a, b, _ = line
        return a * x + b

N, M = map(int,input().split())
B = list(map(int,input().split()))
C = list(map(int,input().split()))
B.sort(reverse=True)
CHT = ConvexHullTrick()
for i in range(N):
    CHT.add_line(i + 1, B[i] * (i + 1), i)
ans = []
for j in range(M):
    a, b, idx = CHT.query(C[j])
    ans.append(a * C[j] + b)
print(*ans)