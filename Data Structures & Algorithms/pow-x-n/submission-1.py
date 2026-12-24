class Solution:
    def myPow(self, x: float, n: int) -> float:

        def recurse(x,n):
            if x == 0:
                return 0
            if n == 0:
                return 1

            res = recurse(x*x,n//2)
            
            # Multiply by x another time if odd number else return result
            return x*res if n%2 else res

       
        out = recurse(x, abs(n))
        return out if n >= 0 else 1/out