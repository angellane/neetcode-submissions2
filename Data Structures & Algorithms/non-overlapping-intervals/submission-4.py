class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        heap = []
        res = 0
        for start, end in intervals:
            heapq.heappush(heap, (start, end))

        heapq.heapify(heap)

        prevEnd = float('-inf')

        while heap:
            start, end = heapq.heappop(heap)
            if start < prevEnd:
                res += 1
            else:
                prevEnd = end

        return res
            
        