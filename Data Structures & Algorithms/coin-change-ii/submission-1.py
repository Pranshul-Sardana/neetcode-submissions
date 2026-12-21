class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        
        # Space-optimized DP (rolling rows)

        # Time complexity O(c*a)
        # Space complexity O(a)
        

        dp=[0]*(amount+1)
        dp[0] = 1
        for coin in coins:
            for i in range(1, amount+1):
                if i - coin >=0:
                    dp[i] += dp[i-coin]
        return dp[-1]