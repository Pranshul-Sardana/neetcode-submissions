class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        # Create a map of courses and pre-rq
        crsPre = {i: [] for i in range(numCourses)}
        for crs, pre in prerequisites:
            crsPre[crs].append(pre)

        # DFS to check if for a course if cycle found
        seen = set()
        def dfs(crs):
            if crs in seen:
                return False
            if crsPre[crs] == []:
                return True

            seen.add(crs)

            for pre in crsPre[crs]:
                if dfs(pre) == False:
                    return False

            seen.remove(crs)
            crsPre[crs] = []
            return True

        # Iterate each course
        for crs, _ in prerequisites:
            if dfs(crs) == False:
                return False
        return True