class Solution:
    def canPartition(self, nums: List[int]) -> bool:

        # 2D DP
        
        target = sum(nums)
        # Take care of odd sums
        if target%2:
            return False

        dp = {}

        def dfs(i, total):
            if total == target//2:
                return True
            if i == len(nums) or total > target//2:
                return False
            if (i,total) in dp:
                return dp[(i,total)]
            
            res = dfs(i+1, total+nums[i]) or dfs(i+1, total)

            dp[(i,total)] = res

            return res

        return dfs(0,0)