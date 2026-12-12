class Solution:
    def kthGrammar(self, n: int, k: int) -> int:
        if n <= 2:
            return int(k == 2)

        row_len = 2 ** (n - 1)
        if k <= row_len // 2:
            return self.kthGrammar(n - 1, k)
        elif k > row_len // 2 and k <= (3 * row_len) // 4:
            return self.kthGrammar(n - 1, k - row_len // 2 + row_len // 4)
        else:
            return self.kthGrammar(n - 1, k - (3 * row_len) // 4)
