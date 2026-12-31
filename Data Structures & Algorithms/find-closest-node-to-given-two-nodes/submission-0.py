class Solution:
    def closestMeetingNode(self, edges: List[int], node1: int, node2: int) -> int:
        n = len(edges)
        visited1 = [False] * n
        visited2 = [False] * n

        while not visited1[node1] or not visited2[node2]:
            visited1[node1] = True
            visited2[node2] = True

            if visited1[node2] or visited2[node1]:
                if visited1[node2] and visited2[node1]:
                    return min(node1, node2)
                return node2 if visited1[node2] else node1

            if edges[node1] >= 0:
                node1 = edges[node1]
            if edges[node2] >= 0:
                node2 = edges[node2]

        return -1
