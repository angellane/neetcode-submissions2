class Solution:
    def frequencySort(self, s: str) -> str:

        count = {}

        for c in s:
            count[c] = 1 + count.get(c, 0)

        res = ''.join(c * count[c] for c in sorted(count.keys(), key=lambda c: count[c], reverse=True))
        
        return res
            
        