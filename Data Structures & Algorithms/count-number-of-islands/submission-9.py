class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        # Practice both DFS and BFS way
        
        # DFS

        rows, cols = len(grid), len(grid[0])
        
        # Seen
        seen = set()

        def dfs(i, j):
            # Stopping criteria: i, j out of range, or 0 or in seen: return
            if (i not in range(rows) or j not in range(cols) or 
                (i,j) in seen or grid[i][j] == "0"):
                return

            # Add location to seen
            seen.add((i, j))

            # dfs in 4 direction
            dfs(i-1, j)
            dfs(i+1, j)
            dfs(i, j-1)
            dfs(i, j+1)

        # Initiate global count
        cnt = 0

        # double iterate
        # If not in seen and element == "1": increment the count and start dfs
        for r in range(rows):
            for c in range(cols):
                if (r,c) not in seen and grid[r][c] == "1":
                    cnt += 1
                    dfs(r, c)
        
        return cnt