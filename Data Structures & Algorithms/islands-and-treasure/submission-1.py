class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        
        #Initiate rows and cols
        rows, cols = len(grid), len(grid[0])
        
        # Visited
        # Deque
        seen = set()
        q = deque()

        def helper(r,c):
            # If invalid location, return
            if r not in range(rows) or c not in range(cols) or (r,c) in seen or grid[r][c] == -1:
                return
            
            # Add valid locations to visited
            seen.add((r,c))
            q.append((r,c))
            

        # Scan the grid to find 0s. Add them to visited and deque
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 0:
                    seen.add((r,c))
                    q.append((r,c))

        # Dist
        dist = 0
        # while elements in deque
        while q:
            for _ in range(len(q)):
                # Pop element (locations)
                r, c = q.popleft()

                # Update the value of the visited location
                grid[r][c] = dist
                
                # Search in 4 directions
                helper(r-1,c)
                helper(r+1,c)
                helper(r,c-1)
                helper(r,c+1)


            #Increase distance
            dist += 1