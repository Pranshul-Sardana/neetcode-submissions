class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        
        rows, cols = len(grid), len(grid[0])

        seen = set()

        def dfs(r,c,count):
            if (r not in range(rows) or c not in range(cols) 
                or (r,c) in seen or grid[r][c]=="0"):
                return

            seen.add((r,c))

            dfs(r-1,c,count)
            dfs(r+1,c,count)
            dfs(r,c-1,count)
            dfs(r,c+1,count)


        count = 0
        for r in range(rows):
            for c in range(cols):
                if ((r,c) not in seen and grid[r][c]=="1"):
                    dfs(r,c,count)
                    count += 1
        return count
