class Solution:
    def rob(self, nums: List[int]) -> int:
        
        def helper(nums):

            rob_l, rob_r = 0, 0

            for i in range(len(nums)):
                temp = rob_r
                rob_r = max(rob_l+nums[i], rob_r)
                rob_l = temp

            return rob_r

        return max(nums[0], helper(nums[1:]), helper(nums[:-1]))