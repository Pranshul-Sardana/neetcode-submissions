class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        
        # Create a connection map
        conMap = {i:[] for i in range(n)}
        for one, two in edges:
            conMap[one].append(two)
            conMap[two].append(one)

        cycle = set()
        visited = set()
        
        def dfs(item, prev):
            if item in visited: 
                return True
            if item in cycle: #0
                return False

            cycle.add(item) #0, 1

            for item2 in conMap[item]: #1,0
                if item2 == prev: #Skip it
                    continue
                if not dfs(item2, item):
                    return False

            cycle.remove(item)
            visited.add(item)

            return True

        for item in conMap:
            if not dfs(item, None):
                return False

        return True and (n-1) == len(edges)