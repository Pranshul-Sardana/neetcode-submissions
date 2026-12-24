class Solution:
    def multiply(self, num1: str, num2: str) -> str:

        if num1 == "0" or num2 == "0":
            return "0"

        # Storing output as an array
        res = [0]*(len(num1)+len(num2))
        num1, num2 = num1[::-1], num2[::-1]

        # Digit by digit multiplications
        for i in range(len(num1)):
            for j in range(len(num2)):
                digit = int(num1[i])*int(num2[j])

                
                res[i+j] += digit
                res[i+j+1] += res[i+j]//10
                res[i+j] %= 10

        # Reverse and skip initial 0s
        res = res[::-1]
        skip_start = True
        out_str = ""
        print(res)

        for item in res:
            # skip initial 0s
            if skip_start:
                if item == 0:
                    continue
                else:
                    skip_start = False

            out_str = out_str+str(item)

        return out_str
                
        

        

        