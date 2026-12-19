class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        
        if sum(nums)%2 == 1:
            return False
        
        dp = set()
        dp.add(0)
        
        for n in nums:
            newDP = dp.copy()
            for d in dp:
                newDP.add(n+d)

            dp = newDP


        return True if sum(nums)//2 in dp else False

