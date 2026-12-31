class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        
        res = max(nums)
        c_min, c_max = 1, 1

        for n in nums: #3
            candidates = (n, c_max * n, c_min * n)
            
            c_max = max(candidates) #8
            c_min = min(candidates) #1

            res = max(res, c_max) # 8
        
        return res