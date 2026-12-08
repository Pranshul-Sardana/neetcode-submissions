class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        
        #Create a hashmap
        crsPre = {i: [] for i in range(numCourses)}
        for crs, pre in prerequisites:
            crsPre[crs].append(pre)
        

        # DFS
        seen = set()
        def dfs(crs):
            # If course is visited return False
            if crs in seen:
                return False
            # If pre-req map is empty, return True
            if crsPre[crs] == []:
                return True

            # Add to visited
            seen.add(crs)

            # For pre-requisits of a course
            for pre in crsPre[crs]:
                # if dfs returns False, return False
                if dfs(pre) == False:
                    return False

            # Remove from visited
            # Empty the pre-req list for the course
            seen.remove(crs)
            crsPre[crs] = []

            return True


        # Iterate for each course
        for crs in crsPre:
            # If false found, return False
            if dfs(crs) == False:
                return False
        # Return True
        return True

        