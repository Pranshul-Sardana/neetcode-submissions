class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        
        res = []

        t,b = 0, len(matrix)
        l,r = 0, len(matrix[0])

        #for r in range(rows)
        while l < r and t < b:
            for col in range(l,r):
                res.append(matrix[t][col])
            t += 1
            if t == b:
                break
            
            for row in range(t,b):
                #print(t,b,row,r)
                res.append(matrix[row][r-1])
            r -= 1
            if l == r:
                break

            for col in range(r-1,l-1,-1):
                res.append(matrix[b-1][col])
            b -= 1
            if t == b:
                break

            for row in range(b-1,t-1,-1):
                res.append(matrix[row][l])
            l += 1

        return res
