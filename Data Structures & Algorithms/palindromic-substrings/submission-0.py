class Solution:
    def countSubstrings(self, s: str) -> int:
        
        # Initiate global count
        cnt = 0

        def findPali(l,r):
            count = 0
            while l <= r:
                # If chars don't match or len exceeds string: return
                if r == len(s) or l < 0 or s[l] != s[r]:
                    return count
                # else increment count
                else:
                    count += 1

                l -= 1
                r += 1

            return count

        # for every element
        for i in range(len(s)):
            # Sample for even and odd
            cnt += findPali(i,i)
            #print(cnt)
            cnt += findPali(i,i+1)
            #print(cnt)
            
        # Return cnt
        return cnt