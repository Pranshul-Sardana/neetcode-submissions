class Solution:
    def isHappy(self, n: int) -> bool:
        
        seen = set()

        while True:
            seen.add(n)
            temp = 0
            while n:
                temp += (n%10)**2
                n = n//10

            n = temp
            
            if n == 1:
                return True
            if n in seen:
                return False
            