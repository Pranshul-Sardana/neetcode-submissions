class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        
        # Adjacency list
        adj = {i:[] for i in range(numCourses)}
        for crs, prq in prerequisites:
            adj[crs].append(prq)

        # Start seen
        seen = set()
        cycle = set()

        order = []

        # Dfs
        def dfs(crs):
            if crs in seen:
                return True
            if crs in cycle:
                return False

            cycle.add(crs)

            for prq in adj[crs]:
                if not dfs(prq):
                    return False

            cycle.remove(crs)
            seen.add(crs)
            order.append(crs)
            return True


        # Iterate
        for crs in adj:
            if not dfs(crs):
                #return False
                return []

        return order

