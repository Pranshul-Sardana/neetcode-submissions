class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:

        # DFS

        # Going from the ocean to the location
        ## Not sure. Still need to think which was we are traversing

        # Initiate rows, cols
        rows, cols = len(heights), len(heights[0])

        # Initiate seen
        pac_visited, atl_visited = set(), set()

        def dfs(r, c, seen, prev):
            if ((r, c) in seen 
            or r not in range(rows)
            or c not in range(cols)
            or heights[r][c] < prev # Which way are we traversing?
            ): 
                return

            seen.add((r,c))

            dfs(r-1, c, seen, heights[r][c])
            dfs(r+1, c, seen, heights[r][c])
            dfs(r, c-1, seen, heights[r][c])
            dfs(r, c+1, seen, heights[r][c])

        # Iterate the top and bottom rows
        for r in range(rows):
            dfs(r, 0, pac_visited, heights[r][0])
            dfs(r, cols-1, atl_visited, heights[r][cols-1])

        # Iterate the left and right cols
        for c in range(cols):
            dfs(0, c, pac_visited, heights[0][c])
            dfs(rows - 1, c, atl_visited, heights[rows-1][c])

        # Iterate every location, check if it is in both, and add them to res
        res = []
        for r in range(rows):
            for c in range(cols):
                if (r,c) in pac_visited and (r,c) in atl_visited:
                    res.append([r,c])

        # return
        return res