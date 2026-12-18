class Solution:
    def sumCounts(self, nums: List[int]) -> int:
        n = len(nums)
        res = 0

        for i in range(n):
            unique = set()
            for j in range(i, n):
                unique.add(nums[j])
                res += len(unique) ** 2

        return res
