class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        

        # Do schedule 2 and try to apply that method here
        crsPrq = {i:[] for i in range(numCourses)}
        for crs, prq in prerequisites:
            crsPrq[crs].append(prq)

        finished = set()
        curr = set()

        def dfs(crs):
            if crs in curr:
                return False
            if crs in finished:
                return True

            curr.add(crs)

            for prq in crsPrq[crs]:
                if not dfs(prq):
                    return False

            curr.remove(crs)
            finished.add(crs)

            return True

        for crs in crsPrq:
            if not dfs(crs):
                return False

        return True

       