class Solution:
    def multiply(self, num1: str, num2: str) -> str:
        
        # Different strip logic. Both acceptable.

        # Step 1: Edge case
        if num1 == "0" or num2 == "0":
            return "0"

        # Store output as an array
        # Reverse numbers
        res = [0]*(len(num1)+len(num2))
        num1, num2 = num1[::-1], num2[::-1] 
        #carry = 0

        # Step 2: Digit by digit 
        for i in range(len(num1)):
            for j in range(len(num2)):
                dig1 = ord(num1[i])-ord("0") #Or
                dig2 = ord(num2[j])-ord("0")

                #prod = (dig1*dig2) #+ carry
                
                res[i+j] += dig1*dig2
                res[i+j+1] += res[i+j]//10
                res[i+j] = res[i+j]%10

        # Step 3: Strip trailing 0s
        strip = len(res)
        for i in range(len(res)-1,-1,-1):
            if res[i] == 0:
                strip -= 1
            else:
                break

        res = res[:strip]
        
        # Step 4: Reverse, gather and return
        out = ""
        for item in res[::-1]:
            out+=str(item)
        
        return out
        