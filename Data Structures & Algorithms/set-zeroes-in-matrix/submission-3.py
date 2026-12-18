class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        
        # T: O(m*n)
        # M: O(1)

        rows, cols = len(matrix), len(matrix[0])
        rowZero = False

        # Scan for 0s and save in 0s
        for r in range(rows):
            for c in range(cols):
                if matrix[r][c] == 0:
                    matrix[0][c] = 0 # Make col 0
                    if r > 0:
                        matrix[r][0] = 0 # Make row 0
                    else:
                        rowZero = True

        # Add 0s (Don't overwrite 0s)
        for r in range(1, rows):
            for c in range(1, cols):
                if matrix[0][c] == 0 or matrix[r][0] == 0:
                    matrix[r][c] = 0

        # Add 0s (with zero row)
        if matrix[0][0] == 0:
            for r in range(rows):
                matrix[r][0] = 0

        # zeroFlag
        if rowZero:
            for c in range(cols):
                matrix[0][c] = 0