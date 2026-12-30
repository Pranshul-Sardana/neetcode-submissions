class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        
        # Reverse
        digits = digits[::-1]
        carry = 1

        # Iterate
        for i in range(len(digits)):
            total = digits[i] + carry
            digits[i] = total%10
            carry = total//10

        if carry:
            digits.append(1)

        # return
        return digits[::-1]