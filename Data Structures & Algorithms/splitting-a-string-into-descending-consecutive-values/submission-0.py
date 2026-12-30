class Solution:
    def splitString(self, s: str) -> bool:
        n = len(s)

        def backtrack(prev, i):
            if i == n:
                return True

            for j in range(i + 1, n + 1):
                num = int(s[i:j])
                if prev == num + 1 and backtrack(num, j):
                    return True

            return False

        for i in range(1, n):
            if backtrack(int(s[:i]), i):
                return True

        return False
