class Solution:
    def countBits(self, n: int) -> List[int]:
        
        # Cache initiated with base cases
        dp = [0]*(n+1)

        # Offset (Helps dynamically update the amount of cache to use)
        offset = 1

        # Iterate
        for i in range(1,n+1): # 0 is already calcualted
            # Update offset
            if i == 2*offset: # Hence, offset will always be <= i
                offset = i

            # Add to dp
            dp[i] = 1 + dp[i-offset]

        # Return
        return dp
