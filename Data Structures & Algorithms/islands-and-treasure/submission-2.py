class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        
        # BFS

        rows, cols = len(grid), len(grid[0])

        # Initiate a seen set
        # Initiate a stack (deque)
        seen = set()
        q = deque()

        def bfs(r, c, d):
            if ((r,c) in seen or
            r not in range(rows) or 
            c not in range(cols) or 
            grid[r][c] == -1):
                return
            
            # Add to stack
            # Add to seen
            seen.add((r,c))
            q.append((r,c))

        # Scan for the chests
        # Iterate 2x
        for r in range(rows):
            for c in range(cols):
                # if found, add to the stack and seen
                if grid[r][c] == 0:
                    seen.add((r,c))
                    q.append((r,c))

        #print(f"{len(q) = }")
        # Initiate distance
        d=0
        # while elements in stack
        while q:
            
            #print(type(q))
            for i in range(len(q)):
                # pop left, bfs in 4 directions
                r, c = q.popleft()
                

                # Update the val 
                grid[r][c] = d

                bfs(r-1,c,d)
                bfs(r+1,c,d)
                bfs(r,c-1,d)
                bfs(r,c+1,d)
                
            # increase distance
            d += 1
            

            