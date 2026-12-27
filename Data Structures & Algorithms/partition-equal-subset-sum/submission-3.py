class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        
        target = sum(nums)
        # Take care of odd sums
        if target%2:
            return False

        dp = {}

        def dfs(i, total):
            if i == len(nums):
                return False
            if total == target//2:
                return True
            if (i,total) in dp:
                return dp[(i,total)]

            res = dfs(i+1, total+nums[i]) or dfs(i+1, total)

            dp[(i,total)] = dfs(i+1, total+nums[i]) or dfs(i+1, total)

            return res

        return dfs(0,0)