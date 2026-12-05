class Solution:
    def minimumPushes(self, word: str) -> int:
        res = chars = 0
        for count in sorted(Counter(word).values(), reverse=True):
            res += (chars // 8 + 1) * count
            chars += 1

        return res
