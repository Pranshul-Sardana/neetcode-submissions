class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        
        # 2D dp

        # Caching (i, a)
        # O(a.c)

        dp = {} 

        # Recurse
        # Edge
        # Iteration
        def dfs(i, rem):
            if rem == 0:
                return 1
            if rem < 0 or i == len(coins):
                return 0
            if (i, rem) in dp:
                return dp[(i,rem)]

            dp[(i,rem)] = dfs(i+1, rem) + dfs(i, rem - coins[i])

            return dp[(i,rem)]

        # Return
        return dfs(0, amount)