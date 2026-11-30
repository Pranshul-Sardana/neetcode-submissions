class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        
        if len(digits) == 0:
            return []

        # Map digits to numbers
        d2c = {"2": "abc", "3": "def", "4": "ghi", "5": "jkl", 
            "6": "mno", "7": "pqrs", "8": "tuv", "9": "wxyz"}

        # Initate a global
        res = []

        def dfs(i, curr):
            # if i == len(digits), append all js to global and return
            if len(curr) == len(digits):
                res.append(curr)
                return
            
            for c in d2c[digits[i]]:
                dfs(i+1,curr+c)
        
        # call dfs
        dfs(0, "")

        # Return
        return res