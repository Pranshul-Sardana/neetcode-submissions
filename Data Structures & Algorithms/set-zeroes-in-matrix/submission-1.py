class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        
        rows, cols = len(matrix), len(matrix[0])

        # Scan for 0s
        seen_r, seen_c = set(), set()
        for r in range(rows):
            for c in range(cols):
                if matrix[r][c] == 0:
                    seen_r.add(r)
                    seen_c.add(c)

        # Add 0s
        for r in range(rows):
            for c in range(cols):
                if r in seen_r or c in seen_c:
                    matrix[r][c] = 0