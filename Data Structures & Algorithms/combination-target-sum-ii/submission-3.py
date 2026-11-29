class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        
        # Bactracking
        
        #Sort
        candidates.sort()

       
        # Global list
        res = []

        def dfs(i, total, items):
            # if total exceeds the target or i equals the length of the list, return 
            # if total mathes, add the local items to global res
            if total == target: # and items not in res
                res.append(items.copy())
                return
            if total > target or i == len(candidates):
                return
            
            #Append to list
            items.append(candidates[i])
            dfs(i+1, total+candidates[i], items)
            # Pop the list
            items.pop()

            #Keep skipping until
            while i+1 < len(candidates) and candidates[i+1] == candidates[i] :
                i+=1
            dfs(i+1, total, items)

        # Run dfs
        dfs(0, 0, [])

        # retrun
        return res