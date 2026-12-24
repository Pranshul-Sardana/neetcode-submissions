class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        
        rows, cols = len(word1)+1, len(word2)+1

        # Minimum changes from that point till the end
        dp = [[0]*cols for _ in range(rows)]

        # base case
        for r in range(rows):
            for c in range(cols):
                if r == (rows-1):
                    dp[r][c] = cols - c - 1
                if c == (cols-1):
                    dp[r][c] = rows - r - 1

        # Iterate
        for r in range(rows-2,-1,-1):
            for c in range(cols-2,-1,-1):
                if word1[r] == word2[c]:
                    dp[r][c] = dp[r+1][c+1]
                else:
                    dp[r][c] = 1 + min(dp[r+1][c+1], dp[r+1][c], dp[r][c+1])

        return dp[0][0]

                
