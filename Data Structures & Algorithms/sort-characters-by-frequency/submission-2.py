class Solution:
    def frequencySort(self, s: str) -> str:
        count = {}
        for c in s:
            count[c] = 1 + count.get(c, 0)

        heap = []
        for c in count:
            heapq.heappush_max(heap, (count[c], c))

        res = ''
        while heap:
            freq, c = heapq.heappop_max(heap)
            res += c * freq
        return res
        