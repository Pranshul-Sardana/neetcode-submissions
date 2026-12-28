class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # Get frequencies
        freq = defaultdict(int) #num: freq

        for num in nums:
            freq[num] += 1

        # Pair all elements
        # paired = [[]*len(nums)] #mistake
        paired = [[] for i in range(len(nums)+1)]
        # for ke, v in freq: #mistake
        for ke, v in freq.items():
            #if v > 0:
            paired[v].append(ke)

        # Get top k
        res = []
        for items in paired[::-1]:
            for item in items:
                res.append(item)
                if len(res) == k:
                    return res