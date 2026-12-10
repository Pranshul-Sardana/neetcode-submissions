class Solution:
    def partition(self, s: str) -> List[List[str]]:
        
        res = []
        curr = []

        def isPal(i,j,s):
            while i < j:
                if s[i] != s[j]:
                    return False
                i += 1
                j -= 1
            return True

        def dfs(i):
            if i == len(s):
                res.append(curr.copy())
                return

            for j in range(i,len(s)):
                if isPal(i, j, s):
                    curr.append(s[i:j+1])
                    dfs(j+1)
                    curr.pop()

        dfs(0)

        return res

                