class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        # Time complexity: O(n*m"n)

        # Solve by Bottom up DP

        dp = [False]*(len(s)+1)
        dp[len(s)] = True

        for i in range(len(s),-1,-1):
            for w in wordDict:
                # If the string we are looking for does not overflow the s
                # and the string matches the word
                if (i+len(w))<=len(s) and s[i:i+len(w)] == w:
                    dp[i] = dp[i+len(w)]
                if dp[i]:
                    break

        return dp[0]

