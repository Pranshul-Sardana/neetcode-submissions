class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        
        # 2D DP (bottom-up grid)

        # Number of ways = Number of ways of using higher denomination + number of ways reaching the amount with the same coin
        # # Number of ways = ways using the next coin + ways reusing the same coin
        

        # Time complexity O(a*c)
        # Space complexity O(a*c)

        

        # caching
        cache = {}

        # base case
        def dfs(i, rem):
            if rem == 0:
                return 1
            if rem < 0 or i == len(coins):
                return 0
            if (i, rem) in cache:
                return cache[(i, rem)]

            cache[(i, rem)] = dfs(i, rem - coins[i]) + dfs(i + 1, rem)
            
            return cache[(i, rem)]

        return dfs(0,amount)