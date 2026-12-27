class Solution:
    def checkPowersOfThree(self, n: int) -> bool:

        def dfs(curr, pow):
            if curr == n:
                return True

            if curr > n or 3 ** pow > n:
                return False
            
            return dfs(curr + 3 ** pow, pow + 1) or dfs(curr, pow + 1)
        
        return dfs(0, 0)