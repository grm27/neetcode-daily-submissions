class Solution:
    def minSteps(self, n: int) -> int:
        answer = 0
        factor = 2
        while factor * factor <= n:
            while n % factor == 0:
                answer += factor
                n //= factor
            factor += 1
        return answer + (n if n > 1 else 0)
