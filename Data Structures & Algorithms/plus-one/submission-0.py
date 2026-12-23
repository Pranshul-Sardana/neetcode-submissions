class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        total = 0

        for i in range(len(digits)-1,-1,-1):
            total += digits[i]*(10**(len(digits)-1-i))

        total += 1

        res = []
        for item in str(total):
            res.append(int(item))

        return res