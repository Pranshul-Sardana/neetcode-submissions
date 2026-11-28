class Solution:
    def partition(self, s: str) -> List[List[str]]:
        
        # Backtracking

        # Global return and local store
        res = []
        curr = []

        # Define isPalin
        def isPalin(s,l,r):
            while l < r:
                if s[l] != s[r]:
                    return False
                l += 1
                r -= 1
            return True

        # dfs
        def dfs(i):
            # Stopping criteria - i = len(s): Append to global, return
            if i == len(s):
                res.append(curr.copy())
                return
            for j in range(i, len(s)):
                #if substring(i,j) is palindrome,
                if isPalin(s, i, j):
                    # Add to local
                    curr.append(s[i:j+1])
                    # Run dfs for s[j+1]
                    dfs(j+1)
                    # Pop
                    curr.pop()

        # call dfs
        dfs(0)
        
        # return global
        return res
