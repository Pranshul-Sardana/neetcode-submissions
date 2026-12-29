class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        
        if len(s1) + len(s2) != len(s3):
            return False

        rows, cols = len(s1), len(s2)
        # Cache: Can a substring be formed starting from that point onwards
        dp = [[False]*(cols+1) for _ in range(rows+1)]
        dp[rows][cols] = True

        for i in range(rows,-1,-1):
            for j in range(cols,-1,-1):
                if i < rows and s3[i+j] == s1[i] and dp[i+1][j]:
                    dp[i][j] = True
                if j < cols and s3[i+j] == s2[j] and dp[i][j+1]:
                    dp[i][j] = True

        return dp[0][0]
