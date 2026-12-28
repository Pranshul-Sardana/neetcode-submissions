class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        #Hashmap
        seen = {}
        freq = {i:[] for i in range(1,len(nums)+1)}

        # Put freq to list
        for n in nums:
            if n in seen:
                freq[seen[n]].remove(n)

                seen[n] += 1
                freq[seen[n]].append(n)

            else:
                freq[1].append(n)
                seen[n] = 1
                
        # Reverse the list
        res = []
        for i in range(len(nums),0,-1):
            for item in freq[i]:
                res.append(item)
                if len(res) == k:
                    return res