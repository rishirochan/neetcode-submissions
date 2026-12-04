from heapq import heapify, heappush, heappop
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        c = Counter(nums)
        heap = []
        for i in c.keys():
            heappush(heap, (c[i], i))
        
        while len(heap) > k:
            heappop(heap)
        
        res = []
        for i in range(len(heap)):
            res.append(heappop(heap)[1])

        return res
