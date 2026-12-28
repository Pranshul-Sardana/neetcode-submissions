class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        
        rows, cols = len(grid), len(grid[0])

        fresh = 0
        rot = deque()
        # Find rotten and fresh
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    fresh += 1
                elif grid[r][c] == 2:
                    rot.append((r,c))

        # Run multi point bfs to identify how others rot
        time = 0

        while rot:

            for i in range(len(rot)):
                r,c = rot.popleft()
                directions = [(r-1,c), (r+1,c), (r,c-1), (r,c+1)]

                for dr, dc in directions:
                    if (dr not in range(rows) or dc not in range(cols) or
                        grid[dr][dc] != 1):
                        continue
                    rot.append((dr,dc))
                    grid[dr][dc] = 2
                    fresh -= 1

            if len(rot) > 0:
                time += 1

        return time if fresh == 0 else -1
