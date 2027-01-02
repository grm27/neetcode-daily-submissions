class Solution:
    def sortJumbled(self, mapping: List[int], nums: List[int]) -> List[int]:
        mapped = []

        for num in nums:
            m = mapping[num] if num == 0 else self.convert(num, mapping)
            mapped.append(m)

        res = sorted(enumerate(nums), key=lambda x: (mapped[x[0]], x[0]))
        return [val for i, val in res]

    def convert(self, n, mapping):
        m = 0
        pos = 1
        while n:
            m += pos * mapping[n % 10]
            n //= 10
            pos *= 10
        return m
