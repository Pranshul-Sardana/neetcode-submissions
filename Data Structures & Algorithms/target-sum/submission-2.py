class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:

        # Cache: Sum at every location
        dp = {}

        # Recurse
        def dfs(i, total):
            # Edge cases
            if i == len(nums):
                if target == total:
                    return 1
                else:
                    return 0
            if (i, total) in dp:
                return dp[(i, total)]

            # Save the newly c
            dp[(i, total)] = dfs(i+1, total-nums[i]) + dfs(i+1, total+nums[i])

            # Recurse
            return dp[(i, total)]

        
        # Return
        return dfs(0,0)
            