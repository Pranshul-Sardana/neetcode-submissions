class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        
        # New pattern

        # Create an adjacency list
        conMap = {i:[] for i in range(n)}
        for one, two in edges:
            conMap[one].append(two)
            conMap[two].append(one)

        visited = set()
        
        def dfs(item, prev):
            if item in visited: #0
                return False

            visited.add(item) #0, 1

            for item2 in conMap[item]: #1,0
                if item2 == prev: #Skip it
                    continue
                if not dfs(item2, item):
                    return False

            return True

        return dfs(0, None) and n == len(visited)