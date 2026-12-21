class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:

        intervals.sort(key = lambda i: i[1])
        prevEnd = intervals[0][1]
        res = 0
        for inter in intervals[1:]:
            if prevEnd > inter[0]:
                res += 1
            else:
                prevEnd = inter[1]
        
        return res

        
        