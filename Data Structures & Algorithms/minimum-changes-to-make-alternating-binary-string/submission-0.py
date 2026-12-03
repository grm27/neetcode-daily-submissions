class Solution:
    def minOperations(self, s: str) -> int:
        curr = count1 = 0
        for c in s:
            if int(c) != curr:
                count1 += 1
            curr ^= 1

        curr = 1
        count2 = 0
        for c in s:
            if int(c) != curr:
                count2 += 1
            curr ^= 1

        return min(count1, count2)
