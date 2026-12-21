class Solution:
    def maximumGain(self, s: str, x: int, y: int) -> int:
        n = len(s)
        greatest = "ab" if x > y else "ba"

        def remove_pairs(string, pattern, score):
            nonlocal s
            stack = []
            res = 0
            for c in s:
                if stack and stack[-1] == pattern[0] and c == pattern[1]:
                    res += score
                    stack.pop()
                else:
                    stack.append(c)
            s = "".join(stack)
            return res

        return remove_pairs(s, greatest, max(x, y)) + remove_pairs(
            s, greatest[::-1], min(x, y)
        )
