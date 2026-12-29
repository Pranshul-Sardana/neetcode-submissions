class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        # XOR
        # a^b^a == a^a^b
        # if x == y, x^y = 0. 0^0 = 0. 0^1 = 1 
        # a^a^b = 0^b = b

        res = 0
        for n in nums:
            res ^= n
        
        return res
