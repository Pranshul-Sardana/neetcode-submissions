class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:

        rows, cols = len(heights), len(heights[0])

        # Seen pac and atl
        pac_seen, atl_seen = set(), set()

        # DFS
        def dfs(r, c, seen, prev):
            if ((r,c) in seen or r not in range(rows)
             or c not in range(cols) or prev>heights[r][c]):
                return

            seen.add((r,c))

            dfs(r-1, c, seen, heights[r][c])
            dfs(r+1, c, seen, heights[r][c])
            dfs(r, c-1, seen, heights[r][c])
            dfs(r, c+1, seen, heights[r][c])
             
            

        # Check rows (Call both Pac and Atl)
        for r in range(rows):
            dfs(r, 0, pac_seen, heights[r][0])
            dfs(r, cols-1, atl_seen, heights[r][cols-1])

        # Check cols
        for c in range(cols):
            dfs(0, c, pac_seen, heights[0][c])
            dfs(rows-1, c, atl_seen, heights[rows-1][c])

        # Iterate to find if one is in another and append those
        res = []
        for (r,c) in pac_seen:
            if (r,c) in atl_seen:
                res.append([r,c])

        # Return
        return res
