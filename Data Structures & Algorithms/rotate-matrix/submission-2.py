class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        
        # 7 - 1 - 3 - 9 - 7
        # 8 - 4 - 2 - 6 - 8
        #(len(m)-1,0) - (0,0) - (0,len(m)-1) - (len(m)-1,len(m)-1)
        #(len(m)-1,1) - (1,0) - (0,len(m)-2) - (len(m)-2,len(m)-2)
        
        #rows, cols

        l, r = 0, len(matrix)-1

        while l < r:
            for i in range(r-l):
                t, b = l, r

                temp = matrix[t][l+i]
                matrix[t][l+i] = matrix[b-i][l]
                matrix[b-i][l] = matrix[b][r-i]
                matrix[b][r-i] = matrix[t+i][r]
                matrix[t+i][r] = temp

            l += 1
            r -= 1
            

            