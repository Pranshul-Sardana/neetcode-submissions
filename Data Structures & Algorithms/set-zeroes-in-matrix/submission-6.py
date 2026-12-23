class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:

        zeroCol = False

        rows, cols = len(matrix), len(matrix[0])
        
        # Scan matrix and make the first row and first col (except oth) 0 if 0 found
        for r in range(rows):
            for c in range(cols):
                if matrix[r][c] == 0:
                    matrix[0][c] = 0

                    if r == 0:
                        zeroCol = True
                    else:
                        matrix[r][0] = 0
        
        # Except row or col 0 
        for r in range(1, rows):
            for c in range(1, cols):
                if matrix[0][c] == 0 or matrix[r][0] == 0:
                    matrix[r][c] = 0
                    

        # Scan the first col and make rows 0
        if matrix[0][0] == 0:
            for r in range(rows):
                matrix[r][0] = 0
        
        # Handle the zeroCol case
        if zeroCol:
            for c in range(cols):
                matrix[0][c] = 0