class Solution:
    def multiply(self, num1: str, num2: str) -> str:

        if num1 == "0" or num2 == "0":
            return "0"
            
        word2num = {"0": 0, "1": 1, "2": 2, "3": 3, 
                    "4": 4, "5": 5, "6": 6, "7": 7, 
                    "8": 8, "9": 9}
        num2str = ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9"]

        def str2int(word):

            ret = 0
            for i in range(len(word)):
                ret += word2num[word[len(word)-i-1]]*(10**(i))

            return ret

        mul = str2int(num1)*str2int(num2)
        print(str2int(num1), str2int(num2), mul)

        out = ""

        #Iterate
        while mul > 0:
            out = num2str[mul%10]+out
            mul = mul//10

        return out