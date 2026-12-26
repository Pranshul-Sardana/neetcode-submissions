class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        
        # coins: 1, 2
        # amount: 2
        # Cache: Coins needed to reach an amount
        dp = [amount+1]*(amount+1) #2
        # Base case
        dp[0] = 0

        # Iteration and conditions: Coins/Amount
        for a in range(amount+1): #am+1 = 3 # 0 
            for c in coins: # 1
                if a - c >= 0: 
                    dp[a] = min(dp[a],1+dp[a-c])

        # Return
        return dp[a] if dp[a] < amount+1 else -1

