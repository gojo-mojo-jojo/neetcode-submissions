class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        
        memo = {}
        def dfs (i, j):

            if j == len(t):
                return 1

            if i >= len(s):
                return 0

            if (i, j) in memo:
                return memo[(i,j)]
            
            
            skip = dfs(i+1, j)

            take = 0
            if s[i] == t[j]:
                take = dfs(i+1, j+1)
            
            memo[(i, j)] = skip + take
            return memo[(i, j)]
        return dfs(0, 0)
