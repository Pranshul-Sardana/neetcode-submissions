class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        
        # Easier to follow and fully acceptable

        # Reverse
        digits = digits[::-1] # Reversing can be directly avoided in for loop
        carry = 1

        # Iterate
        for i in range(len(digits)):
            total = digits[i] + carry
            digits[i] = total%10
            carry = total//10
            # Can break if carry becomes 0
            if not carry:
                break

        if carry:
            digits.append(1)

        # return
        return digits[::-1]