class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        
        rows, cols = len(grid), len(grid[0])
        # Multi-location BFS
        #rotten = []
        rotten = deque()
        fresh = set()

        # Find the initial rotten fruits
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    fresh.add((r,c))
                elif grid[r][c] == 2:
                    rotten.append((r,c))


        # Propogate the rotten
        time = 0
        while rotten:
            for i in range(len(rotten)):
                r, c = rotten.popleft()

                directions = [(r-1,c), (r+1,c), (r,c-1), (r,c+1)]

                for dr, dc in directions:
                    if (dr not in range(rows) or dc not in range(cols) or
                        grid[dr][dc] != 1):
                        continue

                    grid[dr][dc] = 2
                    rotten.append((dr,dc))
                    fresh.remove((dr,dc))

            if len(rotten) > 0:
                time += 1
            
            
            
        return time if len(fresh) == 0 else -1