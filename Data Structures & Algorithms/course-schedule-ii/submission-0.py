class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:

        # Have a pre-rq lookup
        crsPrq = {i: [] for i in range(numCourses)}
        for crs, pre in prerequisites:
            crsPrq[crs].append(pre)

        seen = set()
        res = []

        # dfs
        def dfs(crs):
            if crs in seen:
                return False
            if crsPrq[crs] == []:
                #print(crs, res)
                if crs not in res:
                    res.append(crs)
                return True

            seen.add(crs)

            for prq in crsPrq[crs]:
                if not dfs(prq):
                    return False

            #print(crs, seen)
            seen.remove(crs)
            crsPrq[crs] = []
            
            if crs not in res:
                    res.append(crs)
                
            return True


        # Iterate through all the courses
        for crs in crsPrq:
            #print(crs, crsPrq[crs])
            if not dfs(crs):
                return []
        
        return res