class Solution:
    def countBits(self, n: int) -> List[int]:
        # n: 4
        # range -> [0, 1, 2, 3, 4] -> [00, 01, 10, 11, 100] -> [0, 1, 1, 2, 1]

        res = [0 for _ in range(n+1)]

        for item in range(n+1):
            num = item
            while num:
                res[item] += num%2 #5->1
                num = num >> 1

        return res

