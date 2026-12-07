class Solution:
    def destCity(self, paths: list[list[str]]) -> str:
        candidates = set([end for _, end in paths])

        return candidates.difference(set([start for start, _ in paths])).pop()
