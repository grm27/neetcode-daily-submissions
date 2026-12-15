class Solution:
    def numberOfBeams(self, bank: List[str]) -> int:
        res = prev = 0

        for r in bank:
            devices = list(r).count("1")
            if devices:
                res += devices * prev
                prev = devices

        return res
