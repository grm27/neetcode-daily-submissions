class Solution:
    def mergeArrays(self, nums1: List[List[int]], nums2: List[List[int]]) -> List[List[int]]:
        res = []

        i = j = 0

        while i < len(nums1) and j < len(nums2):
            n1, n2 = nums1[i], nums2[j]
            if n1[0] < n2[0]:
                res.append(n1)
                i += 1
            elif n1[0] == n2[0]:
                res.append([n1[0], n1[1] + n2[1]])
                i += 1
                j += 1
            else:
                res.append(n2)
                j += 1

        res.extend(nums1[i:])
        res.extend(nums2[j:])
        return res
