class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        
        # Adjacency map
        adjMap = {i:[] for i in range(n)}
        for edge in edges: #{0:[1], 1: [0,2]}
            adjMap[edge[0]].append(edge[1])
            adjMap[edge[1]].append(edge[0])

        visited = set()
        cycle = set()
        comps = 0

        # dfs
        def dfs(i, prev): #0, -1
            if i in visited: #
                return

            visited.add(i) #0
            cycle.add(i)

            for j in adjMap[i]: #1
                if j == prev:
                    continue
                else:
                    dfs(j, i)

            cycle.remove(i)


        # call dfs
        for i in range(n): #0
            if i in visited:
                continue
            dfs(i, -1)
            comps+=1

        return comps

