class Solution:
    def sortJumbled(self, mapping: List[int], nums: List[int]) -> List[int]:
        mapped = []

        for i, num in enumerate(nums):
            m = mapping[num] if num == 0 else self.convert(num, mapping)
            mapped.append((m, i))

        return [nums[i] for val, i in sorted(mapped)]

    def convert(self, n, mapping):
        m = 0
        pos = 1
        while n:
            m += pos * mapping[n % 10]
            n //= 10
            pos *= 10
        return m
