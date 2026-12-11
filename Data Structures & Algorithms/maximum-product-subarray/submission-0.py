class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        
        res = max(nums)
        c_min, c_max = 1, 1

        for n in nums: #3
            temp = c_max*n #-24
            c_max = max(c_max*n, c_min*n, n) #8
            c_min = min(temp, c_min*n, n) #1

            res = max(res, c_max) # 8
        
        return res