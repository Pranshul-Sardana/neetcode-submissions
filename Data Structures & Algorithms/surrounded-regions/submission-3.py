class Solution:
    def solve(self, board: List[List[str]]) -> None:
        
        rows, cols = len(board), len(board[0])
        #seen = set()

        # Find all the connecteds Os and mark (rename) them
        def dfs(r, c):
            if (r not in range(rows) or 
                c not in range(cols) or 
                board[r][c] != 'O'):
                return

            board[r][c] = 'temp'

            dfs(r-1, c)
            dfs(r+1, c)
            dfs(r, c-1)
            dfs(r, c+1)


        for r in range(rows):
            for c in range(cols):
                if ((r in [0, rows-1] or 
                    c in [0, cols-1]) and 
                    board[r][c] == 'O'):
                    #continue
                    dfs(r,c)

        # Find the remaining Os and replace them
        for r in range(1, rows-1): #range(rows) (works as well)
            for c in range(1, cols-1): #range(cols)
                if board[r][c] == 'O':
                    board[r][c] = 'X'

        # Unmark the maked Os
        for r in range(rows):
            for c in range(cols):
                if board[r][c] == 'temp':
                    board[r][c] = 'O'