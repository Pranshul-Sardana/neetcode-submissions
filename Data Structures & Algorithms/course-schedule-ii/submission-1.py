class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        
        # Have a pre-rq lookup
        crsPrq = {i: [] for i in range(numCourses)}
        for crs, pre in prerequisites:
            crsPrq[crs].append(pre)

        cycle = set()
        logged = set()
        res = []

        # dfs
        def dfs(crs):
            if crs in cycle:
                return False
            if crs in logged:
                return True

            cycle.add(crs)

            for prq in crsPrq[crs]:
                if not dfs(prq):
                    return False

            #print(crs, seen)
            cycle.remove(crs)
            logged.add(crs)
            res.append(crs)
                
            return True


        # Iterate through all the courses
        for crs in crsPrq:
            #print(crs, crsPrq[crs])
            if not dfs(crs):
                return []
        
        return res