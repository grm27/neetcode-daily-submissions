class Solution:
    def countPaths(self, n: int, roads: List[List[int]]) -> int:
        graph = defaultdict(list)

        for u, v, time in roads:
            graph[u].append((v, time))
            graph[v].append((u, time))

        cost = [float("inf")] * n
        path_count = [0] * n
        path_count[0] = 1
        min_heap = [(0, 0)]
        MOD = 10**9 + 7

        while min_heap:
            time, node = heapq.heappop(min_heap)

            for nei, nei_time in graph[node]:
                if time + nei_time < cost[nei]:
                    cost[nei] = time + nei_time
                    path_count[nei] = path_count[node]
                    heapq.heappush(min_heap, (time + nei_time, nei))
                elif time + nei_time == cost[nei]:
                    path_count[nei] = (path_count[nei] + path_count[node]) % MOD

        return path_count[n - 1]
