class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        
        # Cache
        # dp = [[0]*n for i in range(m)] # Issue: We will need to fill the right and bottom border
        dp = [[1]*n for i in range(m)]

        # Iterate and update
        for i in range(m-2, -1, -1):
            for j in range(n-2, -1, -1):
                dp[i][j] = dp[i+1][j]+dp[i][j+1]

        # Return
        return dp[0][0]
