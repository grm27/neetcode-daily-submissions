class Solution:
    def minStickers(self, stickers: List[str], target: str) -> int:
        target_count = Counter(target)
        s_counts = [Counter(s) for s in stickers]
        n = len(target)
        res = 0

        while n:
            max_s = max_i = 0
            for i, s_count in enumerate(s_counts):
                score = 0
                for c, count in target_count.items():
                    score += min(count, s_count[c])
                if score > max_s:
                    max_i = i
                    max_s = score
            
            max_count = s_counts[max_i]

            if not max_s:
                return -1
            for c in target_count:
                amount = min(target_count[c], max_count[c])
                target_count[c] -= amount
                n -= amount

            res += 1

        return res 
        
