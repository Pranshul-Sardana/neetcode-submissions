class Solution:
    def longestPalindrome(self, s: str) -> str:
        
        
        #Iterate
        max_l = 0
        string = ""

        for a in range(len(s)):
            for l,r in [(a,a),(a,a+1)]:
                
                while l >= 0 and r <len(s) and s[l] == s[r]:
                    if (r-l+1) > max_l:
                        string = s[l:r+1]
                        max_l = r-l
                    l -= 1
                    r += 1
        

        #Return longest
        return string