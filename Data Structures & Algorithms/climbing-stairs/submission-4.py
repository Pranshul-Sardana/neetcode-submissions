class Solution:
    def climbStairs(self, n: int) -> int:
        ## Solving by bottom-up DP ##

        curr, prev = 1, 1

        for _ in range(n-1):
            temp = curr
            curr = curr + prev
            prev = temp

        return curr