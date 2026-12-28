class Solution:
    def hammingWeight(self, n: int) -> int:
        # Method 2

        cnt = 0

        while n:
            n = n & (n-1)
            cnt += 1 # This will be a 0 or 1
            
        return cnt