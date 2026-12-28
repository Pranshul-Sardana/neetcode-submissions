class Solution:
    def hammingWeight(self, n: int) -> int:
        
        # bit shift is efficient for the CPU
        cnt = 0

        while n:
            cnt += n%2 # This will be a 0 or 1
            n = n >> 1 # Bit shift

        return cnt
        

        