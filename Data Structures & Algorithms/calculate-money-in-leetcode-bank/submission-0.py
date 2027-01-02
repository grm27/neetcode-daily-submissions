class Solution:
    def totalMoney(self, n: int) -> int:
        res = 0
        full_weeks = n // 7

        for w in range(full_weeks):
            x, y = 7 + w, w
            res += (x * (x + 1)) // 2 - (y * (y + 1)) // 2

        x = full_weeks + (n % 7)
        return res + (x * (x + 1)) // 2 - (full_weeks * (full_weeks + 1)) // 2
