class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        
        rows, cols = len(grid), len(grid[0])

        visited = set()

        def dfs(r,c,a):
            if ((r,c) in visited
                or r not in range(rows) or c not in range(cols) 
                or grid[r][c] == 0):
                return 0

            visited.add((r,c))

            #a += 1

            return (1 + dfs(r-1,c,a) +
            dfs(r,c-1,a) +
            dfs(r+1,c,a) +
            dfs(r,c+1,a))

            #return a

        max_a = 0
        for r in range(rows):
            for c in range(cols):
                if (r,c) not in visited and grid[r][c] == 1:
                    max_a = max(max_a, dfs(r,c,0))

        return max_a