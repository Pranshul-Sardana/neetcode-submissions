class Solution:
    def isHappy(self, n: int) -> bool:
        
        seen = set()


        def ssq(n):
            total = 0

            while n:
                total += (n%10)**2
                n = n//10

            return total
        
        # Sum of square of digits

        while n not in seen:    
           seen.add(n)
           n = ssq(n)
           #print(n, seen)

        return True if n == 1 else False


        