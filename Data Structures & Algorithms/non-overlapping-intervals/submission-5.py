class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        heap = []
        res = 0
        for start, end in intervals:
            heapq.heappush(heap, (end, start))

        heapq.heapify(heap)

        prevEnd = float('-inf')

        while heap:
            end, start = heapq.heappop(heap)
            if start < prevEnd:
                res += 1
            else:
                prevEnd = end

        return res
            
        