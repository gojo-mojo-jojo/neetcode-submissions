from functools import lru_cache
class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        
        @lru_cache()
        def dfs (i1, i2):

            if i1 not in range(len(text1)) or i2 not in range(len(text2)):
                return 0

            len_subsequence = 0
            if text1[i1] == text2[i2]:
                len_subsequence = 1 + dfs(i1+1, i2+1)
            else:
                len_subsequence = max(dfs(i1+1, i2), dfs(i1, i2+1))

            
            return len_subsequence

        return dfs(0, 0)