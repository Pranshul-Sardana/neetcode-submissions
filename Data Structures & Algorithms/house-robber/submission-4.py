class Solution:
    def rob(self, nums: List[int]) -> int:
        
        # cache: starting from that point what is the next move that can be done? 
        rob1, rob2 = 0, 0

        # iterate/recurse
        # base cases
        for i in range(len(nums)):
            temp = rob2
            rob2 = max(rob1+nums[i], rob2)
            rob1 = temp


        # Call and Return
        return rob2