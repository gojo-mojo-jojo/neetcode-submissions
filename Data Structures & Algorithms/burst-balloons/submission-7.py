class Solution:
    def maxCoins(self, nums: List[int]) -> int:
    
        nums = [1] + nums + [1]
        memo = {}
        def dfs (L, R):
            if L+1 > R:
                return 0

            if (L, R) in memo:
                return memo[(L, R)]
            coins = 0
            max_coins = 0
            for i in range(L+1, R):
                coins = nums[i]*nums[L]*nums[R]
                coins += dfs(L, i) + dfs(i, R)
                max_coins = max(max_coins, coins)

            memo[(L,R)] = max_coins
            return max_coins

        return dfs(0, len(nums)-1)

        
