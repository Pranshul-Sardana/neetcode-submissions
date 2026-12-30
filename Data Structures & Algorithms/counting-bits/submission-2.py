class Solution:
    def countBits(self, n: int) -> List[int]:
        
        dp = [[] for _ in range(n+1)]
        dp[0] = 0

        offset = 1

        for i in range(1,n+1):
            if i == offset*2:
                offset *= 2

            dp[i] = 1 + dp[i-offset]

        return dp