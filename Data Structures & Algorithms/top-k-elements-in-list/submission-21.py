class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
    
        freq = [[] for i in range(len(nums)+1)]

        count = {}

        for num in nums:
            count[num] = count.get(num, 0) + 1

        heap = []
        for num, cnt in count.items():
            
            heapq.heappush(heap, (cnt, num))

            if len(heap) > k:
                heapq.heappop(heap)

        res = []
        for i in range(k):
            res.append(heapq.heappop(heap)[1])

        return res
        

        
