class Solution:
    def rob(self, nums: List[int]) -> int:
        rob_l, rob_r = 0, 0

        for item in nums:
            temp = rob_r
            rob_r = max(item+rob_l, rob_r)
            rob_l = temp

        return max(rob_l, rob_r)


        # [1,1,3,3]
        """
        i   tmp r   l   
        nan nan 0   0   
        0   0   1   0
        1   0   1   1
        2   1   4   1
        3   1   4   4
"""