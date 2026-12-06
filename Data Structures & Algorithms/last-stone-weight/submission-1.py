class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        stonesHeap = [-s for s in stones]

        heapq.heapify(stonesHeap)

        while len(stonesHeap) > 1:
            s1 = -heapq.heappop(stonesHeap)
            s2 = -heapq.heappop(stonesHeap)

            if s1 != s2:
                heapq.heappush(stonesHeap, -(s1-s2))
            
        return -stonesHeap[0] if stonesHeap else 0