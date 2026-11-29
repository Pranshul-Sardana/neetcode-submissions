class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        # Practice both DFS and BFS way
        
        # DFS

        rows, cols = len(grid), len(grid[0])
        
        # Seen
        seen = set()
        q = deque()

        
        # Initate count
        cnt = 0
        #Double iterate
        for r in range(rows):
            for c in range(cols):
                # if in seen or value == "0": continue
                if (r,c) in seen or grid[r][c] == "0":
                    continue
                
                # Increment count
                cnt += 1
                
                # Add to q
                q.append((r,c))
                seen.add((r,c))
                
                while q:
                    # pop r, c from the left
                    r, c = q.popleft()

                    # Add to seen
                    seen.add((r,c))

                    directions = [(-1,0), (1,0), (0,-1), (0,1)]

                    for dr, dc in directions:
                        dr += r
                        dc += c
                        if (dr in range(rows) and dc in range(cols) and 
                            (dr,dc) not in seen and grid[dr][dc] == "1"):
                            q.append((dr,dc))
                            seen.add((dr,dc))

        return cnt
                    
                
                    
                    
