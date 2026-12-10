class Solution:
    def areAlmostEqual(self, s1: str, s2: str) -> bool:
        n = len(s1)
        diff = []

        for i in range(n):
            if s1[i] != s2[i]:
                diff.append((s1[i], s2[i]))

        if not diff:
            return True

        if len(diff) != 2:
            return False

        c1, c2 = diff[0]
        c3, c4 = diff[1]
        return c1 == c4 and c2 == c3
