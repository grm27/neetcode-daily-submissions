class Solution:
    def uncommonFromSentences(self, s1: str, s2: str) -> list[str]:
        count1, count2 = Counter(s1.split()), Counter(s2.split())

        res = []

        for word, count in count1.items():
            if count == 1 and word not in count2:
                res.append(word)

        for word, count in count2.items():
            if count == 1 and word not in count1:
                res.append(word)

        return res
