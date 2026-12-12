class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        
        rows, cols = len(grid), len(grid[0])

        seen = set()

        
        def bfs(r,c):
            q = deque()
            q.append((r,c))
            seen.add((r,c))

            while q:
                r,c = q.popleft()
                locs = [(r-1,c), (r+1,c), (r,c-1), (r,c+1)]

                for dr, dc in locs:
                    if (dr not in range(rows) or dc not in range(cols) 
                        or (dr,dc) in seen or grid[dr][dc]=="0"):
                        continue
                    q.append((dr,dc))
                    seen.add((dr,dc))


        count = 0
        for r in range(rows):
            for c in range(cols):
                if ((r,c) not in seen and grid[r][c]=="1"):
                    bfs(r,c)
                    count += 1

        return count



        