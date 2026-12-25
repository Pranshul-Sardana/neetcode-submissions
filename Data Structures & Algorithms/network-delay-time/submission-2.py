class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        
        # DFS fails here because that goes only 1 directional
        # With BFS, we go layer-by-layer and chose the shorter path in min-heap

        # Time complexity: E (# Edges) V (Nodes/Vertices)? Gemini

        # Create an adjacency map
        adj = {i: [] for i in range(1,n+1)}
        for a,b,c in times:
            adj[a].append((b,c))

        # Put the time first as the minheap can pop the smallest value first
        minheap = [(0, k)] #time/weight, Node
        seen = set()
        t = 0 # Cost to visit the last node
        
        while minheap:
            w1, n1 = heapq.heappop(minheap)

            if n1 in seen:
                continue

            seen.add(n1)
            t = max(t, w1)

            for n2, w2 in adj[n1]:
                if n2 not in seen:
                    heapq.heappush(minheap, (w1+w2, n2))

        return t if len(seen) == n else -1