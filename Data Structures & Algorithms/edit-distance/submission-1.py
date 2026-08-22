class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        memo = {}
        def dfs (i, j):

            if i >= len(word1):
                return len(word2) - j

            if j >= len(word2):
                return len(word1) - i

            if (i,j) in memo:
                return memo[(i,j)]

            res = 0
            if word1[i] == word2[j]:
                res = 0 + dfs(i+1, j+1)
            else:
                insert = 1 + dfs(i, j+1)
                replace = 1 + dfs(i+1, j+1)
                delete = 1 + dfs(i+1, j)
                
                res = min(replace, delete, insert)
            memo[(i,j)] = res
            return res

        return dfs(0, 0)

