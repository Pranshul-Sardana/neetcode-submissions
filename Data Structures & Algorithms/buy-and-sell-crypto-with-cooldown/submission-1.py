class Solution:
    def maxProfit(self, prices: List[int]) -> int:
      
        # cache
        dp = {}

        # Recurse
        def dfs(i, buy):
            # Base case
            if i >= len(prices):
                return 0
            if (i, buy) in dp:
                return dp[(i, buy)]

            # Condition
            cool = dfs(i+1, buy)
            if buy:
                buying = dfs(i+1, not buy) - prices[i]
                dp[(i, buy)] = max(cool, buying)
            else:
                selling = dfs(i+2, not buy) + prices[i]
                dp[(i, buy)] = max(cool, selling)

            return dp[(i, buy)]

        # Call dfs and return
        return dfs(0, True)