class Solution:
    def change(self, amount: int, coins: List[int]) -> int:

        #Same as solution 1 but you start from 0 and you add up to total. 

        dp = {}

        def dfs(i, total):
            if total == amount:
                return 1
            if total > amount or i == len(coins):
                return 0
            if (i, total) in dp:
                return dp[(i, total)]

            dp[(i, total)] = dfs(i + 1, total) + dfs(i, total + coins[i])
            return dp[(i, total)]

        return dfs(0, 0)