class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        
        # Solving by XOR (^)
        # XOR results in 1 when bits are different
        # So, same: n = 0 -> 0 ^ 0 = 0 == n
        # different: n = 0 -> 1 ^ 0 = 1 == n

        # Another important property: 
        # a ^ b ^ a == (a ^ a) ^ b
        # as a ^ a == 0 -> (a ^ a) ^ b = 0 ^ b = b


        res = 0 # n ^ 0 = n

        for n in nums:
            res = n ^ res
            

        return res


        # for [3,2,3]
        # n = 3, res = 3
        # n = 2, res = 1
        # n = 3, res = 2

        # for [7,6,6,7,8]
        # n = 7, res = 7
        # n = 6, res = 1
        # n = 6, res = 7
        # n = 7, res = 0
        # n = 8, res = 8