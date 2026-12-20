class Solution:
    def findCircleNum(self, isConnected: List[List[int]]) -> int:
        n = len(isConnected)
        rep = [i for i in range(n)]

        for i in range(n):
            for j in range(i + 1, n):
                if isConnected[i][j]:
                    self.union(i, j, rep)

        return len(set([self.find(i, rep) for i in range(n)]))

    def union(self, a, b, rep):
        rep_a = self.find(a, rep)
        rep_b = self.find(b, rep)

        if rep_a != rep_b:
            rep[rep_b] = rep_a

    def find(self, a, rep):
        if a == rep[a]:
            return rep[a]

        rep_a = self.find(rep[a], rep)
        rep[a] = rep_a
        return rep_a
