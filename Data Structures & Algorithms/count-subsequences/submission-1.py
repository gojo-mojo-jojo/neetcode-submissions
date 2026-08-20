from functools import lru_cache
class Solution:
    def numDistinct(self, s: str, t: str) -> int:

        #res = []
        #curr = []
        #memo = {}
        @lru_cache
        def dfs (i, curr):

            if len(curr) == len(t):
                #curr_str = "".join(curr)
                if curr == t:
                    return 1
                return 0
            
            if i >= len(s):
                return 0

            #curr.append(s[i])
            take = dfs(i+1, curr + s[i])
            #curr.pop()
            skip = dfs(i+1, curr)

            return take + skip

        return dfs(0, "")        