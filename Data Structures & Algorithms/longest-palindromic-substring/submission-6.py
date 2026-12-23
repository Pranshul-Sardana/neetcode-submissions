class Solution:
    def longestPalindrome(self, s: str) -> str:
        

        max_l = 0
        sub = ""

        for i in range(len(s)):
            for l, r in [(i,i), (i,i+1)]:
                while l >= 0 and r < len(s) and s[l] == s[r]:
                    if r+1-l > max_l:
                        max_l = max(max_l, r+1-l)
                        sub = s[l:r+1]
    
                    l -= 1
                    r += 1

        return sub