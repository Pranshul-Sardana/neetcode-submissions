class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        # Union-Find (Disjoint Set Union) soltuion

        # Define parent
        par = [i for i in range(n)] # Initiate with self parent
        #Define rank of each parent
        rank = [1]*n # Initiate with 1

        # Find the supreme parent
        def find(n1):
            res = n1 # avoid mutating n1

            # Find the suprement parent
            while res != par[res]:
                par[res] = par[par[res]] # Grand parent becomes parent
                res = par[res] # Parent becomes current

            return res

            

        # Do we need to merge two groups?
        def union(n1, n2):
            p1, p2 = find(n1), find(n2)
            
            # No absorption
            if p1 == p2:
                return 0

            # Larger absorbes the smaller
            # par[smaller] = larger
            if rank[p1] > rank[p2]:
                par[p2] = p1
                rank[p1] += rank[p2]
            else:
                par[p1] = p2
                rank[p2] += rank[p1]

            return 1



        # Result = #nodes - #Union
        # Iterate through each edge to find union
        res = n
        for n1, n2 in edges:
            res -= union(n1, n2)

        return res