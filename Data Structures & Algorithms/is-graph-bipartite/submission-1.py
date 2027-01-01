class Solution:
    def isBipartite(self, graph: List[List[int]]) -> bool:
        n = len(graph)
        group = [None] * n

        def dfs(node, parent, g):
            if group[node] is not None:
                return group[node] == g

            group[node] = g

            for nei in graph[node]:
                if nei != parent and not dfs(nei, node, g ^ 1):
                    return False
            return True

        for i in range(n):
            if group[i] is None and not dfs(i, -1, 0):
                return False

        return True
