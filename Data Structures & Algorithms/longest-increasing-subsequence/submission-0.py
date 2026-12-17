class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        
        # Caching
        lis = [1]*len(nums)

        # Iteration
        for i in range(len(nums)-1,-1,-1):
            for j in range(i+1, len(nums)):
                if nums[i] < nums[j]:
                    lis[i] = max(lis[i],1+lis[j])

        # Return
        return max(lis)