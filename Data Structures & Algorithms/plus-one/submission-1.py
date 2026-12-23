class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        digits = digits[::-1]
        carry, i = True, 0

        while carry:
            # In range, keep the carry on till valie
            if i < len(digits):
                if digits[i] == 9:
                    digits[i] = 0
                else:
                    digits[i] += 1
                    carry = False
            # Last carry in case the loop does not terminiate
            else:
                digits.append(1)
                carry = False

            i += 1

        return digits[::-1]