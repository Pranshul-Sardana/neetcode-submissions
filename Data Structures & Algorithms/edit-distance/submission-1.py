class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        
        rows, cols = len(word1), len(word2)

        # Minimum changes from that point till the end
        dp = [[0]*(cols+1) for _ in range(rows+1)]

        # base case
        for r in range(rows+1):
            for c in range(cols+1):
                if r == (rows):
                    dp[r][c] = cols - c
                if c == (cols):
                    dp[r][c] = rows - r

        # Iterate
        for r in range(rows-1,-1,-1):
            for c in range(cols-1,-1,-1):
                if word1[r] == word2[c]:
                    dp[r][c] = dp[r+1][c+1]
                else:
                    dp[r][c] = 1 + min(dp[r+1][c+1], dp[r+1][c], dp[r][c+1])

        return dp[0][0]

                
