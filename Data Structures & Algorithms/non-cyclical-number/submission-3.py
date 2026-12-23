class Solution:
    def isHappy(self, n: int) -> bool:
        
        seen = set()

        # Algo
        def sumOfSquares(val):
            total = 0

            while val:
                total += (val%10)**2
                val = val//10

            return total

        
        while n not in seen:
            seen.add(n)

            n = sumOfSquares(n)

            if n == 1:
                return True


        return False