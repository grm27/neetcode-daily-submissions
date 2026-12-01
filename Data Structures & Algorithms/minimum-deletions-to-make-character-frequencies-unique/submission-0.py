class Solution:
    def minDeletions(self, s: str) -> int:
        count = Counter(s)
        freq = defaultdict(int)

        for char, count in count.items():
            freq[count] += 1

        max_heap = [(-f, count) for f, count in freq.items()]
        heapq.heapify(max_heap)

        res = 0
        while max_heap:
            f, count = heapq.heappop(max_heap)
            count -= 1
            res += count

            if f + 1 < 0 and count:
                if max_heap and f + 1 == max_heap[0][0]:
                    count += heapq.heappop(max_heap)[1]
                heapq.heappush(max_heap, (f + 1, count))

        return res
