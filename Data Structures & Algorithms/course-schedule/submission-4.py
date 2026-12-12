class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        
        crsPrq = {i:[] for i in range(numCourses)}
        for crs, prq in prerequisites:
            crsPrq[crs].append(prq)

        prq_seen = set()

        def dfs(crs):
            if crs in prq_seen:
                return False

            if crsPrq[crs] == []:
                return True

            prq_seen.add(crs)

            for prq in crsPrq[crs]:
                if not dfs(prq):
                    return False

            prq_seen.remove(crs)
            crsPrq[crs] = []


            return True


        for crs in crsPrq:
            if not dfs(crs):
                return False
            

        return True