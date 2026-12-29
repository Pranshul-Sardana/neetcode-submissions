class Solution:
    def hammingWeight(self, n: int) -> int:
        
        # Practice both??

        # Move by 1 bit: n >> 1

        res = 0
        while n:
            res += n%2
            n = n//2

        return res
        