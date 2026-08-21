from functools import lru_cache
class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        
        memo = {}
        @lru_cache
        def dfs (i, rem_amount):

            if (i, rem_amount) in memo:
                return memo[(i, rem_amount)]

            if rem_amount == 0:
                return 1

            if i >= len(coins) or rem_amount < 0:
                return 0
            
            res = 0
            # res += dfs(i+1, rem_amount)

            # res += dfs(i+1, rem_amount - coins[i])

            for j in range(i, len(coins)):
                res += dfs(j, rem_amount - coins[j])
            
            memo[(i, rem_amount)] = res
            return res

        return dfs(0, amount)
