class Solution:
    def multiply(self, num1: str, num2: str) -> str:
        
        # Handle edge case
        if num1 == "0" or num2 == "0":
            return "0"

        # Reverse and multiply
        res = [0]*(len(num1)+len(num2))
        num1, num2 = num1[::-1], num2[::-1]

        for i in range(len(num1)):
            for j in range(len(num2)):
                dig1 = ord(num1[i]) - ord("0")
                dig2 = ord(num2[j]) - ord("0")

                res[i+j] += dig1*dig2
                res[i+j+1] += res[i+j]//10
                res[i+j] = res[i+j]%10

        # Strip leading 0s
        strip = len(res)
        for item in res[::-1]:
            if item == 0:
                strip -= 1
            else:
                break

        res = res[:strip]

        # Reverse and return
        out = ""
        for item in res[::-1]:
            out += str(item)

        return out