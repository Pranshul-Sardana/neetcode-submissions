class Solution:
    def climbStairs(self, n: int) -> int:
        
        one, two = 1, 1 # zero and 1st loc

        for _ in range(n-1): # n = 3 # n-1 = 2 # range 1
            temp = two # 2
            two = one + two # 3
            one = temp # 2

        return two # 2