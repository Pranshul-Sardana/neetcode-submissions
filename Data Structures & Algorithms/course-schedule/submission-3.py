class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        
        #cp map
        crsPre = {i: [] for i in range(numCourses)}
        for crs, pre in prerequisites:
            crsPre[crs].append(pre)

        seen = set()
        # dfs
        def dfs(crs):
            if crs in seen:
                return False
            if crsPre[crs] == []:
                return True

            seen.add(crs)

            for pre in crsPre[crs]:
                if not dfs(pre):
                    return False

            seen.remove(crs)
            crsPre[crs] = []
            return True

        # Iterate
        for crs in crsPre:
            if not dfs(crs):
                return False
        return True