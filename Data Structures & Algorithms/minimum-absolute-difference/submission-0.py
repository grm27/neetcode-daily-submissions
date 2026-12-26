class Solution:
    def minimumAbsDifference(self, arr: list[int]) -> list[list[int]]:
        arr.sort()
        res = []
        min = float("inf")

        for i in range(len(arr) - 1):
            diff = arr[i + 1] - arr[i]
            if diff > min:
                continue
            if diff < min:
                min = diff
                res.clear()
            res.append([arr[i], arr[i + 1]])

        return res
