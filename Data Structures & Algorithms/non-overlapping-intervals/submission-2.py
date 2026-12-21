class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        
        heap = []
        for start, end in intervals:
            heapq.heappush(heap, (end, start))

        res = 0
        prevEnd = heapq.heappop(heap)[0]

        while heap:
            end, start = heapq.heappop(heap)
            if start < prevEnd:
                res += 1
            else:
                prevEnd = end

        
        return res